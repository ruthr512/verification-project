import cocotb

from cocotb.clock import Clock
from fifo_reference_test import FifoReferenceTest

from suite_runner import TestRunner
from fifo_basic_test import FifoBasicTest
from fifo_empty_test import FifoEmptyTest
from fifo_reset_test import FifoResetTest
from fifo_reset_after_write_test import FifoResetAfterWriteTest
from fifo_write_one_test import FifoWriteOneTest
from fifo_write_read_one_test import FifoWriteReadOneTest
from fifo_write_read_two_test import FifoWriteReadTwoTest
from fifo_write_four_test import FifoWriteFourTest
from fifo_overflow_test import FifoOverflowTest
from fifo_full_then_read_test import FifoFullThenReadTest
from fifo_write_read_four_test import FifoWriteReadFourTest
from fifo_simultaneous_test import FifoSimultaneousTest


@cocotb.test()
async def test_fifo_suite(dut):

    # Start one shared clock
    cocotb.start_soon(
        Clock(dut.clk, 10, unit="ns").start()
    )

    # Define all tests
    tests = [
        FifoBasicTest(),
        FifoEmptyTest(),
        FifoResetTest(),
        FifoResetAfterWriteTest(),
        FifoWriteOneTest(),
        FifoWriteReadOneTest(),
        FifoWriteReadTwoTest(),
        FifoWriteFourTest(),
        FifoOverflowTest(),
        FifoFullThenReadTest(),
        FifoWriteReadFourTest(),
        FifoSimultaneousTest(),
        FifoReferenceTest()
    ]

    # Create the test runner
    runner = TestRunner(tests)

    # Execute all tests
    await runner.run_all(dut)