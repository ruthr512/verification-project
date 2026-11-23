
from cocotb.triggers import RisingEdge, ReadOnly
from test_case import TestCase


class FifoResetAfterWriteTest(TestCase):

    async def setup(self, dut):
        dut.reset.value = 1
        dut.write_en.value = 0
        dut.read_en.value = 0
        dut.data_in.value = 0

        await RisingEdge(dut.clk)

        dut.reset.value = 0

    async def run(self, dut):
        # Write data AA
        dut.data_in.value = 0xAA
        dut.write_en.value = 1

        await RisingEdge(dut.clk)

        dut.write_en.value = 0

        # Apply reset after writing
        dut.reset.value = 1

        await RisingEdge(dut.clk)

        dut.reset.value = 0

        await RisingEdge(dut.clk)

    async def check(self, dut):
        await ReadOnly()

        empty = int(dut.empty.value)
        full = int(dut.full.value)
        data_out = int(dut.data_out.value)

        assert empty == 1, (
            f"Reset error: FIFO should be empty, got empty={empty}"
        )

        assert full == 0, (
            f"Reset error: FIFO should not be full, got full={full}"
        )

        assert data_out == 0, (
            f"Reset error: expected data_out=0, got {data_out:#04x}"
        )
