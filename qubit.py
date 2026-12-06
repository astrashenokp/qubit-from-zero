import math

def probabilities(state):
  a,b = state
  p0 = abs(a) ** 2
  p1 = abs(b) ** 2
  return p0, p1

def hadamard(state):
  a,b = state
  A = (a+b) / 2**0.5
  B = (a-b) / 2**0.5
  return A, B

def test_state_a():
  s = 1 / 2**0.5
  p0, p1 = probabilities(hadamard((s, s)))
  assert abs(p0 - 1.0) < 1e-9
  assert abs(p1 - 0.0) < 1e-9

def test_state_b():
  s = 1 / 2**0.5
  p0, p1 = probabilities(hadamard((s, -s)))
  assert abs(p0 - 0.0) < 1e-9
  assert abs(p1 - 1.0) < 1e-9

test_state_a()
test_state_b()

def to_polar(z):
  z = complex(z)
  length = (z.real ** 2 + z.imag ** 2) ** 0.5
  angle = math.degrees(math.atan2(z.imag, z.real))
  return length, angle

print(to_polar(1 + 1j))       
print(to_polar(-1 / 2**0.5))  
print(to_polar(-1j))          