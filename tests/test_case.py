class TestCase:

    async def execute(self, dut):
        await self.setup(dut)
        await self.run(dut)
        await self.check(dut)

    async def setup(self, dut):
        raise NotImplementedError

    async def run(self, dut):
        raise NotImplementedError

    async def check(self, dut):
        raise NotImplementedError