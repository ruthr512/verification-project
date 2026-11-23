from cocotb.triggers import RisingEdge, ReadOnly

from test_case import TestCase


class FifoBasicTest(TestCase):

    async def setup(self, dut):
        # Initialize signals
        dut.reset.value = 1
        dut.write_en.value = 0
        dut.read_en.value = 0
        dut.data_in.value = 0

        # Apply reset
        await RisingEdge(dut.clk)
        dut.reset.value = 0

    async def run(self, dut):
        # Write
        dut.data_in.value = 0xAA
        dut.write_en.value = 1

        await RisingEdge(dut.clk)
        dut.write_en.value = 0

        # Read
        dut.read_en.value = 1

        await RisingEdge(dut.clk)
        dut.read_en.value = 0

    async def check(self, dut):
        await ReadOnly()

        expected = 0xAA
        actual = int(dut.data_out.value)

        assert actual == expected, (
            f"FIFO read error: expected {expected:#04x}, "
            f"got {actual:#04x}"
        )