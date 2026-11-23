
from unittest import result

from cocotb.triggers import Timer


class TestRunner:

    def __init__(self, tests):
        self.tests = tests

    async def run_all(self, dut):

        results = []

        for index, test in enumerate(self.tests):

            test_name = type(test).__name__

            print(f"\n[ RUN ] {test_name}")

            try:
                await test.execute(dut)

            except AssertionError as error:
                results.append({
                    "test": test_name,
                    "status": "FAIL",
                    "error": str(error)
                })
                print(f"[ FAIL ] {test_name}: {error}")

            else:
                results.append({
                    "test": test_name,
                    "status": "PASS",
                    "error": None
                })
                print(f"[ PASS ] {test_name}")

            if index < len(self.tests) - 1:
                await Timer(1, unit="ns")

        print("\n========== RAW RESULTS ==========")

        for result in results:
                print(result)

        print("\n========== TEST SUMMARY ==========")
        print(f"Total:  {len(results)}")

        passed = sum(
            1 for result in results
            if result["status"] == "PASS"
        )

        failed = sum(
            1 for result in results
            if result["status"] == "FAIL"
        )

        print(f"Passed: {passed}")
        print(f"Failed: {failed}")

        if failed:
            names = ", ".join(
                result["test"]
                for result in results
                if result["status"] == "FAIL"
            )
            raise AssertionError(f"Test suite failed: {names}")
