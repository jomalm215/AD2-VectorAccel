`timescale 1ns/1ps

module tb_vectoraccel_m2;
    localparam integer ELEMENTS = 16;
    localparam integer WORK_CYCLES = 16;
    localparam integer RANDOM_CASES = 1000;

    logic clk = 1'b0;
    logic rst_n = 1'b0;
    logic start = 1'b0;
    logic [127:0] a_flat = '0;
    logic [127:0] b_flat = '0;
    logic busy;
    logic result_valid;
    logic signed [19:0] result;
    logic signed [7:0] a_lane [0:15];
    logic signed [7:0] b_lane [0:15];
    integer expected;
    integer lane;
    integer cycles;
    integer case_number;
    integer random_case;
    integer seed;
    integer first_expected;

    always #5 clk = ~clk;

    vectoraccel_m2 dut (
        .clk(clk),
        .rst_n(rst_n),
        .start(start),
        .a_flat(a_flat),
        .b_flat(b_flat),
        .busy(busy),
        .result_valid(result_valid),
        .result(result)
    );

    task automatic clear_vectors;
        integer i;
        begin
            for (i = 0; i < 16; i = i + 1) begin
                a_lane[i] = 0;
                b_lane[i] = 0;
            end
        end
    endtask

    // Independent software-style reference calculation.  The packed DUT
    // inputs and this expected value are both derived from signed lane values.
    function automatic integer software_reference;
        integer i;
        begin
            software_reference = 0;
            for (i = 0; i < ELEMENTS; i = i + 1) begin
                software_reference = software_reference
                    + $signed(a_lane[i]) * $signed(b_lane[i]);
            end
        end
    endfunction

    task automatic pack_vectors;
        integer i;
        begin
            a_flat = '0;
            b_flat = '0;
            for (i = 0; i < ELEMENTS; i = i + 1) begin
                a_flat[i * 8 +: 8] = a_lane[i];
                b_flat[i * 8 +: 8] = b_lane[i];
            end
            expected = software_reference();
        end
    endtask

    task automatic pulse_start;
        begin
            @(negedge clk);
            start = 1'b1;
            @(negedge clk);
            start = 1'b0;
            if (!busy) begin
                $display("M2 FAIL: busy did not assert after start");
                $fatal(1);
            end
        end
    endtask

    task automatic wait_and_check(input integer required_cycles);
        integer expected_value;
        begin
            expected_value = expected;
            cycles = 0;
            while (!result_valid) begin
                @(posedge clk);
                #1;
                cycles = cycles + 1;
                if (!result_valid && !busy) begin
                    $display("M2 FAIL: busy deasserted before result_valid");
                    $fatal(1);
                end
                if (cycles > WORK_CYCLES) begin
                    $display("M2 FAIL: timeout waiting for result_valid");
                    $fatal(1);
                end
            end
            case_number = case_number + 1;
            if (cycles != required_cycles) begin
                $display("M2 FAIL case=%0d result_valid latency=%0d expected=%0d", case_number, cycles, required_cycles);
                $fatal(1);
            end
            if (busy) begin
                $display("M2 FAIL case=%0d busy remained high with result_valid", case_number);
                $fatal(1);
            end
            if ($signed(result) != expected_value) begin
                $display("M2 FAIL case=%0d expected=%0d actual=%0d", case_number, expected_value, $signed(result));
                $fatal(1);
            end
            @(posedge clk);
            #1;
            if (result_valid) begin
                $display("M2 FAIL case=%0d result_valid was wider than one clock", case_number);
                $fatal(1);
            end
        end
    endtask

    task automatic run_case;
        begin
            pack_vectors();
            pulse_start();
            wait_and_check(WORK_CYCLES);
        end
    endtask

    initial begin
        case_number = 0;
        seed = 32'h6D325EED;

        // Reset outputs and idle state.
        repeat (3) @(posedge clk);
        #1;
        if (busy || result_valid || result !== 20'sd0) begin
            $display("M2 FAIL: reset state invalid");
            $fatal(1);
        end
        @(negedge clk);
        rst_n = 1'b1;

        clear_vectors();
        a_lane[0] = 102;
        b_lane[0] = 8;
        run_case();

        clear_vectors();
        a_lane[0] = 12;
        b_lane[0] = -8;
        run_case();

        clear_vectors();
        run_case();

        clear_vectors();
        for (lane = 0; lane < 16; lane = lane + 1) begin
            a_lane[lane] = 127;
            b_lane[lane] = 127;
        end
        run_case();

        clear_vectors();
        for (lane = 0; lane < 16; lane = lane + 1) begin
            a_lane[lane] = -128;
            b_lane[lane] = 127;
        end
        run_case();

        clear_vectors();
        for (lane = 0; lane < 16; lane = lane + 1) begin
            a_lane[lane] = -128;
            b_lane[lane] = -128;
        end
        run_case();

        // A start asserted while busy must not replace the latched request.
        clear_vectors();
        for (lane = 0; lane < 16; lane = lane + 1) begin
            a_lane[lane] = 1;
            b_lane[lane] = 1;
        end
        pack_vectors();
        pulse_start();
        repeat (3) @(posedge clk);
        #1;
        for (lane = 0; lane < 16; lane = lane + 1) begin
            a_lane[lane] = 127;
            b_lane[lane] = 127;
        end
        pack_vectors();
        @(negedge clk);
        start = 1'b1;
        @(negedge clk);
        start = 1'b0;
        expected = 16;
        // Four accumulation clocks have elapsed before wait_and_check.
        wait_and_check(12);

        // Reset while busy cancels work and restores idle state.
        clear_vectors();
        a_lane[0] = 7;
        b_lane[0] = 9;
        pack_vectors();
        pulse_start();
        repeat (4) @(posedge clk);
        @(negedge clk);
        rst_n = 1'b0;
        #1;
        if (!busy) begin
            $display("M2 FAIL: synchronous reset changed busy before a rising edge");
            $fatal(1);
        end
        @(posedge clk);
        #1;
        if (busy || result_valid || result !== 20'sd0) begin
            $display("M2 FAIL: reset during busy did not restore reset state");
            $fatal(1);
        end
        @(negedge clk);
        rst_n = 1'b1;

        // The clock immediately following result_valid may accept the next
        // request: there is no required idle bubble between transactions.
        clear_vectors();
        for (lane = 0; lane < ELEMENTS; lane = lane + 1) begin
            a_lane[lane] = lane - 8;
            b_lane[lane] = 3;
        end
        pack_vectors();
        first_expected = expected;
        pulse_start();
        cycles = 0;
        while (!result_valid) begin
            @(posedge clk);
            #1;
            cycles = cycles + 1;
            if (cycles > WORK_CYCLES) begin
                $display("M2 FAIL: timeout in consecutive-transaction test");
                $fatal(1);
            end
        end
        if (cycles != WORK_CYCLES || busy || $signed(result) != first_expected) begin
            $display("M2 FAIL: first consecutive transaction result/timing invalid");
            $fatal(1);
        end
        case_number = case_number + 1;

        clear_vectors();
        for (lane = 0; lane < ELEMENTS; lane = lane + 1) begin
            a_lane[lane] = 2;
            b_lane[lane] = lane;
        end
        pack_vectors();
        @(negedge clk);
        start = 1'b1;
        @(posedge clk);
        #1;
        if (!busy || result_valid) begin
            $display("M2 FAIL: consecutive transaction was not accepted immediately");
            $fatal(1);
        end
        @(negedge clk);
        start = 1'b0;
        wait_and_check(WORK_CYCLES);

        for (random_case = 0; random_case < RANDOM_CASES; random_case = random_case + 1) begin
            for (lane = 0; lane < ELEMENTS; lane = lane + 1) begin
                a_lane[lane] = $random(seed);
                b_lane[lane] = $random(seed);
            end
            run_case();
        end

        $display(
            "M2 PASS: %0d completed cases (%0d randomized) plus reset, busy/start, and consecutive checks",
            case_number,
            RANDOM_CASES
        );
        $finish;
    end
endmodule
