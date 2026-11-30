module alu (
    input logic [2:0] alu_control,
    input logic [31:0] src1,
    input logic [31:0] src2,

    output logic [31:0] alu_result,
    output logic zero

);


always_comb begin
    case (alu_control)
        // add
        3'b000 : alu_result = src1 + src2;
        // and
        3'b010 : alu_result = src1 & src2;
        // or
        3'b011 : alu_result = src1 | src2;
        // unimplemented :')
        default : alu_result = 32'b0;
    endcase
end

assign zero = alu_result == 32'b0;

endmodule



