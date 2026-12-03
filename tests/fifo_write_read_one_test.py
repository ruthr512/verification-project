
from cocotb.triggers import RisingEdge, ReadOnly, Timer
from test_case import TestCase


class FifoWriteReadOneTest(TestCase):

    async def setup(self, dut):
        dut.reset.value = 1
        dut.write_en.value = 0
        dut.read_en.value = 0
        dut.data_in.value = 0

        await RisingEdge(dut.clk)
        dut.reset.value = 0

    async def run(self, dut):
        # Write data
        dut.data_in.value = 0xA5
        dut.write_en.value = 1

        await RisingEdge(dut.clk)

        # Read data
        dut.write_en.value = 0
        dut.read_en.value = 1

        await RisingEdge(dut.clk)
        await ReadOnly()

        self.actual_data = int(dut.data_out.value)

        # Signals cannot be written during the ReadOnly phase
        await Timer(1, unit="ns")

        dut.read_en.value = 0

    async def check(self, dut):
        expected_data = 0xA5

        assert self.actual_data == expected_data, (
            f"Read error: expected {expected_data:#04x}, "
            f"got {self.actual_data:#04x}"
        )

        empty = int(dut.empty.value) 

        assert empty == 1, (
            f"FIFO should be empty after read, got {empty}"
        )
