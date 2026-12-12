import argparse


R = 0
O = 1
Y = 2
G = 3
B = 4
V = 5
mapping = { 'r': R, 'o': O, 'y': Y, 'g': G, 'b': B, 'v': V }

""" Transition table:

S | R | O | Y | G | B | V
R | 6 | 1 | 2 | 3 | 4 | 5
O | 5 | 6 | 1 | 2 | 3 | 4
Y | 4 | 5 | 6 | 1 | 2 | 3
G | 3 | 4 | 5 | 6 | 1 | 2
B | 2 | 3 | 4 | 5 | 6 | 1
V | 1 | 2 | 3 | 4 | 5 | 6

Equation:

f(s, a) = ((a - s) + 6) % 6
"""


def length(state: int, action: int) -> int:
  if state == action: return 6
  return (action - state) % 6


if __name__ == "__main__":
  parser = argparse.ArgumentParser("robot-program")
  parser.add_argument("program", type=str, help="path to program source")
  args = parser.parse_args()


  with open(args.program) as f:
    programs = [[mapping[c] for c in line.strip()] for line in f.readlines()]


  for program in programs:
    state = R
    distance = 0
  
    for action in program:
      distance += length(state, action)
      state = (state + length(state, action)) % 6

    print(distance)
