
from fifo_model import FifoModel

model = FifoModel(depth=4)

# Reset
model.reset()

assert model.is_empty()
assert not model.is_full()

# Write
assert model.write(0xAA)
assert model.write(0xBB)

assert not model.is_empty()

# Read
data = model.read()
assert data == 0xAA

data = model.read()
assert data == 0xBB

assert model.is_empty()

print("Reference Model: ALL CHECKS PASSED")
