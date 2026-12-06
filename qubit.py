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

s = 1 / 2**0.5
state_a = (s, s)
print(probabilities(hadamard(state_a)))