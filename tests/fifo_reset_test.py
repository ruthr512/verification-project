
from cocotb.triggers import RisingEdge, ReadOnly
from test_case import TestCase


class FifoResetTest(TestCase):

    async def setup(self, dut):
        dut.reset.value = 1
        dut.write_en.value = 0
        dut.read_en.value = 0
        dut.data_in.value = 0

        await RisingEdge(dut.clk)

        dut.reset.value = 0

    async def run(self, dut):
        # Reset was applied during setup.
        # No additional operation is needed.

        await RisingEdge(dut.clk)

    async def check(self, dut):
        await ReadOnly()

        empty = int(dut.empty.value)
        full = int(dut.full.value)
        data_out = int(dut.data_out.value)

        assert empty == 1, (
            f"Reset error: expected empty=1, got {empty}"
        )

        assert full == 0, (
            f"Reset error: expected full=0, got {full}"
        )

        assert data_out == 0, (
            f"Reset error: expected data_out=0, got {data_out}"
        )
