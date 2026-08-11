`timescale 1ns/1ps

module tb_dot_product_int8_comb;
    logic [127:0] a_flat;
    logic [127:0] b_flat;
    logic signed [19:0] result;
    logic signed [7:0] a_lane [0:15];
    logic signed [7:0] b_lane [0:15];
    integer expected;
    integer lane;
    integer case_number;
    integer random_case;
    integer seed;

    dot_product_int8_comb dut (
        .a_flat(a_flat),
        .b_flat(b_flat),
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

    task automatic check_case;
        integer i;
        begin
            expected = 0;
            for (i = 0; i < 16; i = i + 1) begin
                a_flat[i * 8 +: 8] = a_lane[i];
                b_flat[i * 8 +: 8] = b_lane[i];
                expected = expected + a_lane[i] * b_lane[i];
            end
            #1;
            case_number = case_number + 1;
            if ($signed(result) != expected) begin
                $display("M1 FAIL case=%0d expected=%0d actual=%0d", case_number, expected, $signed(result));
                $fatal(1);
            end
        end
    endtask

    initial begin
        a_flat = '0;
        b_flat = '0;
        case_number = 0;
        seed = 32'h51A2C3D4;

        // Directed positive result: 102 * 8 = 816.
        clear_vectors();
        a_lane[0] = 102;
        b_lane[0] = 8;
        check_case();

        // Directed negative result: 12 * -8 = -96.
        clear_vectors();
        a_lane[0] = 12;
        b_lane[0] = -8;
        check_case();

        // Zero vectors.
        clear_vectors();
        check_case();

        // Positive INT8 extreme used in the historical M1 report.
        clear_vectors();
        for (lane = 0; lane < 16; lane = lane + 1) begin
            a_lane[lane] = 127;
            b_lane[lane] = 127;
        end
        check_case();

        // Mixed-sign INT8 extreme used in the historical M1 report.
        clear_vectors();
        for (lane = 0; lane < 16; lane = lane + 1) begin
            a_lane[lane] = -128;
            b_lane[lane] = 127;
        end
        check_case();

        // Full positive mathematical maximum.
        clear_vectors();
        for (lane = 0; lane < 16; lane = lane + 1) begin
            a_lane[lane] = -128;
            b_lane[lane] = -128;
        end
        check_case();

        for (random_case = 0; random_case < 500; random_case = random_case + 1) begin
            for (lane = 0; lane < 16; lane = lane + 1) begin
                a_lane[lane] = $random(seed);
                b_lane[lane] = $random(seed);
            end
            check_case();
        end

        $display("M1 PASS: %0d directed/random cases", case_number);
        $finish;
    end
endmodule

