
from cocotb.triggers import RisingEdge, ReadOnly
from test_case import TestCase


class FifoWriteOneTest(TestCase):

    async def setup(self, dut):
        dut.reset.value = 1
        dut.write_en.value = 0
        dut.read_en.value = 0
        dut.data_in.value = 0

        await RisingEdge(dut.clk)
        dut.reset.value = 0

    async def run(self, dut):
        dut.data_in.value = 0xA5
        dut.write_en.value = 1

        await RisingEdge(dut.clk)

        dut.write_en.value = 0

    async def check(self, dut):
        await ReadOnly()

        empty = int(dut.empty.value)
        full = int(dut.full.value)

        assert empty == 0, (
            f"Write error: expected empty=0, got {empty}"
        )

        assert full == 0, (
            f"Write error: expected full=0, got {full}"
        )
