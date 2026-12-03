
from cocotb.triggers import RisingEdge, ReadOnly, Timer
from test_case import TestCase


class FifoWriteReadFourTest(TestCase):

    async def setup(self, dut):
        dut.reset.value = 1
        dut.write_en.value = 0
        dut.read_en.value = 0
        dut.data_in.value = 0

        await RisingEdge(dut.clk)
        dut.reset.value = 0

    async def run(self, dut):
        values = [0x11, 0x22, 0x33, 0x44]

        # Write four values
        for value in values:
            dut.data_in.value = value
            dut.write_en.value = 1

            await RisingEdge(dut.clk)

        dut.write_en.value = 0

        # Read four values
        self.reads = []
        dut.read_en.value = 1

        for _ in values:
            await RisingEdge(dut.clk)
            await ReadOnly()

            self.reads.append(int(dut.data_out.value))

        # Signals cannot be written during the ReadOnly phase
        await Timer(1, unit="ns")

        dut.read_en.value = 0

    async def check(self, dut):
        expected = [0x11, 0x22, 0x33, 0x44]

        assert self.reads == expected, (
            f"FIFO order error: expected {[hex(v) for v in expected]}, "
            f"got {[hex(v) for v in self.reads]}"
        )

        empty = int(dut.empty.value)
        full = int(dut.full.value)

        assert empty == 1, (
            f"FIFO should be empty after four reads, got empty={empty}"
        )

        assert full == 0, (
            f"FIFO should not be full after four reads, got full={full}"
        )
