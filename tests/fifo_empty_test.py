from cocotb.triggers import RisingEdge, ReadOnly

from test_case import TestCase


class FifoEmptyTest(TestCase):

    async def setup(self, dut):
        dut.reset.value = 1
        dut.write_en.value = 0
        dut.read_en.value = 0
        dut.data_in.value = 0

        await RisingEdge(dut.clk)

        dut.reset.value = 0

    async def run(self, dut):

        # Write AA
        dut.data_in.value = 0xAA
        dut.write_en.value = 1

        await RisingEdge(dut.clk)
        dut.write_en.value = 0

        # Read AA - FIFO becomes empty
        dut.read_en.value = 1

        await RisingEdge(dut.clk)
        dut.read_en.value = 0

        # Try reading from empty FIFO
        dut.read_en.value = 1

        await RisingEdge(dut.clk)
        dut.read_en.value = 0

    async def check(self, dut):
        await ReadOnly()

        actual = int(dut.data_out.value)
        empty = int(dut.empty.value)

        assert actual == 0xAA, (
            f"Underflow error: data_out changed unexpectedly: {actual:#04x}"
        )

        assert empty == 1, (
            "FIFO should remain empty after an invalid read"
        )