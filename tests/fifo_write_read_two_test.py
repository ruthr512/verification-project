
from cocotb.triggers import RisingEdge, ReadOnly, Timer
from test_case import TestCase


class FifoWriteReadTwoTest(TestCase):

    async def setup(self, dut):
        dut.reset.value = 1
        dut.write_en.value = 0
        dut.read_en.value = 0
        dut.data_in.value = 0

        await RisingEdge(dut.clk)
        dut.reset.value = 0

    async def run(self, dut):
        # Write first value
        dut.data_in.value = 0xAA
        dut.write_en.value = 1

        await RisingEdge(dut.clk)

        # Write second value
        dut.data_in.value = 0xBB

        await RisingEdge(dut.clk)

        # Start reading
        dut.write_en.value = 0
        dut.read_en.value = 1

        # Read first value
        await RisingEdge(dut.clk)
        await ReadOnly()

        self.first_read = int(dut.data_out.value)

        # Read second value
        await RisingEdge(dut.clk)
        await ReadOnly()

        self.second_read = int(dut.data_out.value)

        # Signals cannot be written during the ReadOnly phase
        await Timer(1, unit="ns")

        dut.read_en.value = 0

    async def check(self, dut):
        assert self.first_read == 0xAA, (
            f"First read error: expected 0xAA, "
            f"got {self.first_read:#04x}"
        )

        assert self.second_read == 0xBB, (
            f"Second read error: expected 0xBB, "
            f"got {self.second_read:#04x}"
        )

        empty = int(dut.empty.value)

        assert empty == 1, (
            f"FIFO should be empty after two reads, got {empty}"
        )
