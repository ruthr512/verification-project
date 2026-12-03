
class Checker:

    def __init__(self):
        self.passed = 0
        self.failed = 0

    def check(self, expected, actual, signal_name="value"):

        if expected == actual:
            self.passed += 1
            print(
                f"[ PASS ] {signal_name}: "
                f"expected={expected}, actual={actual}"
            )
            return True

        self.failed += 1
        print(
            f"[ FAIL ] {signal_name}: "
            f"expected={expected}, actual={actual}"
        )

        return False
