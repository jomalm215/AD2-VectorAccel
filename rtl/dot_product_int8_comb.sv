// M1: combinational signed INT8 dot product, fixed at 16 elements.
// Lane 0 occupies bits [7:0]. A signed 20-bit result covers the complete
// mathematical range: -260096 through +262144.
module dot_product_int8_comb (
    input  logic [127:0] a_flat,
    input  logic [127:0] b_flat,
    output logic signed [19:0] result
);
    integer lane;
    integer signed sum;

    always_comb begin
        sum = 0;
        for (lane = 0; lane < 16; lane = lane + 1) begin
            sum = sum
                + $signed(a_flat[lane * 8 +: 8])
                * $signed(b_flat[lane * 8 +: 8]);
        end
        result = sum;
    end
endmodule

