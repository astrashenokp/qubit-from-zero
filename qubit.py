def probabilities(state):
  a,b = state
  p0 = abs(a) ** 2
  p1 = abs(b) ** 2
  return p0, p1
