module cpu(
    input logic clk,
    input logic rst_n
);


// program counterrrrr 

reg [31:0] pc;
logic [31:0] pc_next;

always_comb begin : pcSelect
    pc_next = pc + 4;
end

always @(posedge clk) begin
    if(rst_n == 0) begin
        pc <= 32'b0;
    end else begin
        pc <= pc_next;
    end
end

// instruction memory

wire [31:0] instruction; // ROM !

memory #(
    .mem_init("./test_imemory.hex")    
) instruction_memory(
    // memory inputs
    .clk(clk),
    .address(pc),
    .write_data(32'b0),
    .write_enable(1'b0),
    .rst_n(1'b1),
    //memory outputs
    .read_data(instruction)

);


// control

// intercepts instruction data, generates control signals accordingly in cu
// in cu
logic [6:0] op;
assign op = instruction[6:0];
logic [2:0] f3;
assign f3 = instruction[14:12];
logic [6:0] f7;
assign f7 = instruction[31:25];
// out of cu
wire alu_zero;
wire[2:0] alu_control;
wire[1:0] imm_source;
wire mem_write;
wire reg_write;
// out mux wires
wire alu_source;
wire write_back_source;

control control_unit(
    .op(op),
    .func3(f3),
    .func7(f7),
    .alu_zero(alu_zero),
     
    // out
    .alu_control(alu_control),
    .imm_source(imm_source),
    .mem_write(mem_write),
    .reg_write(reg_write),
    
    // mux out
    .alu_source(alu_source),
    .write_back_source(write_back_source)

);

// regfile


logic[4:0] source_reg1;
assign source_reg1 = instruction[19:15];
logic[4:0] source_reg2;
assign source_reg2 = instruction[24:20];
logic [4:0] dest_reg;
assign dest_reg = instruction[11:7];
wire[31:0] read_reg1;
wire[31:0] read_reg2;
wire[31:0] mem_read;

logic[31:0] write_back_data;
always_comb begin : write_back_source_select 
    case(write_back_source)
        1'b1 : write_back_data = mem_read;
        default : write_back_data = alu_result;
    endcase 
end

registers regfile(

    .clk(clk),
    .rst_n(rst_n),
    
    .address1(source_reg1),
    .address2(source_reg2),

    // read out
    .read_data1(read_reg1),
    .read_data2(read_reg2),

    .write_enable(reg_write),
    .write_data(write_back_data),
    .address3(dest_reg)
);

// sign extend

logic[24:0] raw_imm;
assign raw_imm = instruction[31:7];
wire[31:0] immediate;

signext sign_extender(
    .raw_src(raw_imm),
    .imm_source(imm_source),
    .immediate(immediate)
);

// alu
wire[31:0] alu_result;
logic[31:0] alu_src2;

always_comb begin : alu_source_select
    case(alu_source)
        1'b1 : alu_src2 = immediate;
        default : alu_src2 = read_reg2;
    endcase
end

alu alu_inst(
    .alu_control(alu_control),
    .src1(read_reg1),
    .src2(alu_src2),
    .alu_result(alu_result),
    .zero(alu_zero)
);


// data mem


memory #(
    .mem_init("./test_dmemory.hex")
) data_memory(
    // memory inputs
    .clk(clk),
    .address(alu_result),
    .write_data(read_reg2),
    .write_enable(mem_write),
    .rst_n(1'b1),

    //memory output
    .read_data(mem_read)
);


endmodule
