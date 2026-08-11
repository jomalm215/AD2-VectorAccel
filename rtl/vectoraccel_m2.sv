// M2 research RTL: one signed INT8 multiply-accumulate per clock.
//
// Protocol:
// - start is sampled only when busy == 0.
// - Inputs are latched on an accepted start.
// - busy remains high for 16 accumulation clocks.
// - result_valid pulses for one clock with the completed signed result.
// - start while busy is ignored.
// - rst_n is an active-low synchronous reset.

`timescale 1ns/1ps

module vectoraccel_m2 (
    input  logic clk,
    input  logic rst_n,
    input  logic start,
    input  logic [127:0] a_flat,
    input  logic [127:0] b_flat,
    output logic busy,
    output logic result_valid,
    output logic signed [19:0] result
);
    logic [127:0] latched_a;
    logic [127:0] latched_b;
    logic [3:0] element_index;
    logic signed [19:0] accumulator;
    logic signed [7:0] current_a;
    logic signed [7:0] current_b;
    logic signed [15:0] current_a_extended;
    logic signed [15:0] current_b_extended;
    logic signed [15:0] current_product;
    logic signed [19:0] current_product_extended;

    always_comb begin
        current_a = $signed(latched_a[element_index * 8 +: 8]);
        current_b = $signed(latched_b[element_index * 8 +: 8]);
        current_a_extended = {{8{current_a[7]}}, current_a};
        current_b_extended = {{8{current_b[7]}}, current_b};
        current_product = current_a_extended * current_b_extended;
        // Make the widening explicit.  A signed INT8 product needs 16 bits;
        // the 20-bit accumulator covers the full 16-lane dot-product range.
        current_product_extended = {{4{current_product[15]}}, current_product};
    end

    always_ff @(posedge clk) begin
        if (!rst_n) begin
            latched_a   <= '0;
            latched_b   <= '0;
            element_index <= '0;
            accumulator <= '0;
            busy         <= 1'b0;
            result_valid <= 1'b0;
            result       <= '0;
        end else begin
            result_valid <= 1'b0;
            if (!busy) begin
                if (start) begin
                    latched_a    <= a_flat;
                    latched_b    <= b_flat;
                    element_index <= '0;
                    accumulator  <= '0;
                    busy         <= 1'b1;
                end
            end else if (element_index == 4'd15) begin
                result       <= accumulator + current_product_extended;
                result_valid <= 1'b1;
                busy         <= 1'b0;
            end else begin
                accumulator  <= accumulator + current_product_extended;
                element_index <= element_index + 1'b1;
            end
        end
    end
endmodule
