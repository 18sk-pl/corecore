import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge

def binary_to_hex(bin_str):
    hex_str = hex(int(str(bin_str), 2))[2:]
    hex_str = hex_str.zfill(8)
    
    return hex_str.upper()

def hex_to_bin(hex_str):
    bin_str = bin(int(str(hex_str), 16))[2:]
    bin_str = bin_str.zfill(32)
    return bin_str.upper()

async def cpu_reset(dut):
    dut.rst_n.value = 0
    await RisingEdge(dut.clk)
    dut.rst_n.value = 1
    await RisingEdge(dut.clk)

@cocotb.test()
async def cpu_insrt_test(dut):
 
    cocotb.start_soon(Clock(dut.clk, 1, unit="ns").start())
    await RisingEdge(dut.clk)
    await cpu_reset(dut)
    # lw x18 0x8 (x0)
    print("\n\nLW TEST\n\n")
    
    # load data from dmem @ 0x08 == 0xDEADBEEF --> x18

    await RisingEdge(dut.clk)

    assert binary_to_hex(dut.regfile.registers[18].value) == "DEADBEEF"

    #sw x18 0xC (x0)
    print("\n\nSW TEST\n\n")
    test_address = (0xC // 4) # byte address but made out of words (seen by software)
    # second instruction from imem stores data from x18-->0xDEADBEEF from previos LW @ 0x000..C

    assert binary_to_hex(dut.data_memory.mem[test_address].value) == "F2F2F2F2"

    await RisingEdge(dut.clk)

    assert binary_to_hex(dut.data_memory.mem[test_address].value) == "DEADBEEF"

    # expected result of x18 + x19
    expected_result = (0xDEADBEEF + 0x00000AAA) & 0xFFFFFFFF 
    await RisingEdge(dut.clk)
    assert binary_to_hex(dut.regfile.registers[19].value) == "00000AAA"
    await RisingEdge(dut.clk) # add x20 x18 x19
    assert binary_to_hex(dut.regfile.registers[20].value) == hex(expected_result)[2:].upper()

    # AND test
    expected_result = expected_result & 0xDEADBEEF
    await RisingEdge(dut.clk)
    assert binary_to_hex(dut.regfile.registers[21].value) == "DEAD8889"
 
    # OR test 
    print("\n\nOR TEST\n\n")
    await RisingEdge(dut.clk)
    assert binary_to_hex(dut.regfile.registers[5].value) == "125F552D"
    await RisingEdge(dut.clk)
    assert binary_to_hex(dut.regfile.registers[6].value) == "7F4FD46A"
    await RisingEdge(dut.clk)
    assert binary_to_hex(dut.regfile.registers[7].value) == "7F5FD56F"
       
