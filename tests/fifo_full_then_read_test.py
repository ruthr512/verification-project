
from cocotb.triggers import RisingEdge, ReadOnly, Timer
from test_case import TestCase


class FifoFullThenReadTest(TestCase):

    async def setup(self, dut):
        dut.reset.value = 1
        dut.write_en.value = 0
        dut.read_en.value = 0
        dut.data_in.value = 0

        await RisingEdge(dut.clk)
        dut.reset.value = 0

    async def run(self, dut):
        # Fill the FIFO
        values = [0x11, 0x22, 0x33, 0x44]

        for value in values:
            dut.data_in.value = value
            dut.write_en.value = 1

            await RisingEdge(dut.clk)

        dut.write_en.value = 0

        # Read one value from the full FIFO
        dut.read_en.value = 1

        await RisingEdge(dut.clk)
        await ReadOnly()

        self.data_out = int(dut.data_out.value)
        self.full = int(dut.full.value)
        self.empty = int(dut.empty.value)

        # Signals cannot be written during the ReadOnly phase
        await Timer(1, unit="ns")

        dut.read_en.value = 0

    async def check(self, dut):
        assert self.data_out == 0x11, (
            f"Read error: expected 0x11, got {self.data_out:#04x}"
        )

        assert self.full == 0, (
            f"FIFO should not be full after a read, got full={self.full}"
        )

        assert self.empty == 0, (
            f"FIFO should not be empty, got empty={self.empty}"
        )
