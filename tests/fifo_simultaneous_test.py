
from cocotb.triggers import RisingEdge, ReadOnly, Timer
from test_case import TestCase


class FifoSimultaneousTest(TestCase):

    async def setup(self, dut):
        dut.reset.value = 1
        dut.write_en.value = 0
        dut.read_en.value = 0
        dut.data_in.value = 0

        await RisingEdge(dut.clk)
        dut.reset.value = 0

    async def run(self, dut):
        # Write first value
        dut.data_in.value = 0xA5
        dut.write_en.value = 1

        await RisingEdge(dut.clk)

        # Write second value and read the first one at the same time
        dut.data_in.value = 0xB6
        dut.read_en.value = 1

        await RisingEdge(dut.clk)
        await ReadOnly()

        self.first_read = int(dut.data_out.value)

        # Signals cannot be written during the ReadOnly phase
        await Timer(1, unit="ns")

        # Read the second value
        dut.write_en.value = 0

        await RisingEdge(dut.clk)
        await ReadOnly()

        self.second_read = int(dut.data_out.value)

        await Timer(1, unit="ns")

        dut.read_en.value = 0

    async def check(self, dut):
        assert self.first_read == 0xA5, (
            f"Simultaneous read error: expected 0xA5, "
            f"got {self.first_read:#04x}"
        )

        assert self.second_read == 0xB6, (
            f"Second read error: expected 0xB6, "
            f"got {self.second_read:#04x}"
        )

        empty = int(dut.empty.value)

        assert empty == 1, (
            f"FIFO should be empty after both reads, got empty={empty}"
        )
