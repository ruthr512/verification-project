
from cocotb.triggers import RisingEdge, ReadOnly, Timer
from test_case import TestCase


class FifoOverflowTest(TestCase):

    async def setup(self, dut):
        dut.reset.value = 1
        dut.write_en.value = 0
        dut.read_en.value = 0
        dut.data_in.value = 0

        await RisingEdge(dut.clk)
        dut.reset.value = 0

    async def run(self, dut):
        # Write 5 values into a FIFO with depth 4.
        # The fifth write (0x55) must be ignored.
        values = [0x11, 0x22, 0x33, 0x44, 0x55]

        for value in values:
            dut.data_in.value = value
            dut.write_en.value = 1

            await RisingEdge(dut.clk)

        dut.write_en.value = 0

        await ReadOnly()

        self.full = int(dut.full.value)

        # Signals cannot be written during the ReadOnly phase
        await Timer(1, unit="ns")

        # Read all 4 values
        self.reads = []
        dut.read_en.value = 1

        for _ in range(4):
            await RisingEdge(dut.clk)
            await ReadOnly()

            self.reads.append(int(dut.data_out.value))

        await Timer(1, unit="ns")

        dut.read_en.value = 0

    async def check(self, dut):
        assert self.full == 1, (
            f"FIFO should be full after 5 writes, got full={self.full}"
        )

        expected = [0x11, 0x22, 0x33, 0x44]

        assert self.reads == expected, (
            f"Overflow error: expected reads {[hex(v) for v in expected]}, "
            f"got {[hex(v) for v in self.reads]}"
        )

        empty = int(dut.empty.value)

        assert empty == 1, (
            f"FIFO should be empty after 4 reads, got {empty}"
        )
