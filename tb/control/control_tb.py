import cocotb
from cocotb.triggers import Timer
@cocotb.test()
async def lw_control_test(dut):
    # test singals for lw 
    await Timer(1, unit="ns")
    dut.op.value = 0b0000011 # I-TYPE
    await Timer(1, unit="ns")

    assert dut.alu_control.value == "000"
    assert dut.imm_source.value == "00"
    assert dut.mem_write.value == "0"
    assert dut.reg_write.value == "1"
    # mux sources
    assert dut.alu_source.value == "1"
    assert dut.write_back_source.value == "1"


@cocotb.test()
async def sw_control_test(dut):
    # test signals for sw
    await Timer(10, unit="ns")
    dut.op.value = 0b0100011 # S-TYPE
    await Timer(1, unit="ns")
    assert dut.alu_control.value == "000"
    assert dut.imm_source.value == "01"
    assert dut.mem_write.value == "1"
    assert dut.reg_write.value == "0"
    # mux sources
    assert dut.alu_source.value == "1"


@cocotb.test()
async def add_control_test(dut):
    # test signals for add
    await Timer(10, unit="ns")
    dut.op.value = 0b0110011 # R-TYPE

    dut.func3.value = 0b000
    await Timer(1, unit="ns")
    assert dut.alu_control.value == "000"
    assert dut.mem_write.value == "0"
    assert dut.reg_write.value == "1"
    
    assert dut.alu_source.value == "0"
    assert dut.write_back_source.value == "0"


@cocotb.test()
async def and_control_test(dut):
    # AND test signals
    await Timer(10, unit="ns")
    dut.op.value = 0b0110011 # R-TYPE

    dut.func3.value = 0b111
    await Timer(1, unit="ns")
    assert dut.alu_control.value == "010"
    assert dut.mem_write.value == "0"
    assert dut.reg_write.value == "1"
    # mux sources
    assert dut.alu_source.value == "0"
    assert dut.write_back_source.value == "0"

@cocotb.test()
async def and_control_test(dut):
    # AND test signals
    await Timer(10, unit="ns")
    dut.op.value = 0b0110011 # R-TYPE

    dut.func3.value = 0b110
    await Timer(1, unit="ns")
    assert dut.alu_control.value == "011"
    assert dut.mem_write.value == "0"
    assert dut.reg_write.value == "1"
    # mux sources
    assert dut.alu_source.value == "0"
    assert dut.write_back_source.value == "0"


