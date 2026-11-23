
from cocotb.triggers import RisingEdge, ReadOnly
from test_case import TestCase


class FifoWriteFourTest(TestCase):

    async def setup(self, dut):
        dut.reset.value = 1
        dut.write_en.value = 0
        dut.read_en.value = 0
        dut.data_in.value = 0

        await RisingEdge(dut.clk)
        dut.reset.value = 0

    async def run(self, dut):
        values = [0x11, 0x22, 0x33, 0x44]

        for value in values:
            dut.data_in.value = value
            dut.write_en.value = 1

            await RisingEdge(dut.clk)

        dut.write_en.value = 0

    async def check(self, dut):
        await ReadOnly()

        full = int(dut.full.value)
        empty = int(dut.empty.value)

        assert full == 1, (
            f"FIFO should be full, got full={full}"
        )

        assert empty == 0, (
            f"FIFO should not be empty, got empty={empty}"
        )
