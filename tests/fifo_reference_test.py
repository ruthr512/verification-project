
from cocotb.triggers import RisingEdge, ReadOnly, Timer
from test_case import TestCase
from fifo_model import FifoModel
from checker import Checker


class FifoReferenceTest(TestCase):

    async def setup(self, dut):
        self.model = FifoModel(depth=4)

        dut.reset.value = 1
        dut.write_en.value = 0
        dut.read_en.value = 0
        dut.data_in.value = 0

        self.model.reset()

        await RisingEdge(dut.clk)
        await Timer(1, unit="ns")

        dut.reset.value = 0

        self.checker = Checker()

        

    async def run(self, dut):

        # Write 0xAA
        data = 0xAA

        dut.data_in.value = data
        dut.write_en.value = 1

        self.model.write(data)

        await RisingEdge(dut.clk)
        await Timer(1, unit="ns")

        dut.write_en.value = 0

        # Write 0xBB
        data = 0xBB

        dut.data_in.value = data
        dut.write_en.value = 1

        self.model.write(data)

        await RisingEdge(dut.clk)
        await Timer(1, unit="ns")

        dut.write_en.value = 0

        # Read first value
        dut.read_en.value = 1

        expected_data = self.model.read()

        await RisingEdge(dut.clk)
        await Timer(1, unit="ns")

        actual_data = int(dut.data_out.value)

        self.checker.check(expected_data, actual_data, "data_out")

        dut.read_en.value = 0

        # Read second value
        dut.read_en.value = 1

        expected_data = self.model.read()

        await RisingEdge(dut.clk)
        await Timer(1, unit="ns")

        actual_data = int(dut.data_out.value)

        self.checker.check(expected_data, actual_data, "data_out")

        dut.read_en.value = 0

    async def check(self, dut):
        await ReadOnly()

        actual_empty = int(dut.empty.value)
        expected_empty = self.model.is_empty()

        actual_full = int(dut.full.value)
        expected_full = self.model.is_full()

        self.checker.check(expected_empty, actual_empty, "empty")
        self.checker.check(expected_full, actual_full, "full")

        assert self.checker.failed == 0, (
        f"Verification failed: "
        f"{self.checker.failed} mismatches"
        )
