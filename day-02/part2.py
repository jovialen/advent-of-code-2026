import argparse
import numpy as np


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


def max_length(state: int, actions: list[int], counts: list[int]) -> int:
  max_length_found = 0
  
  for i in range(len(actions)):
    if counts[i] == 0:
      continue
    
    action = actions[i]
    count = counts[i]
    
    switch_value = length(state, action)
    repeat_value = (count - 1) * 6
    
    counts[i] = 0
    child_value = max_length(action, actions, counts)
    counts[i] = count
    
    total_value = switch_value + repeat_value + child_value
    max_length_found = max(max_length_found, total_value)
  
  return max_length_found


if __name__ == "__main__":
  parser = argparse.ArgumentParser("robot-program")
  parser.add_argument("program", type=str, help="path to program source")
  args = parser.parse_args()


  with open(args.program) as f:
    programs = [np.array([mapping[c] for c in line.strip()]) for line in f.readlines()]


  for program in programs:
    actions = np.unique_counts(program)
    print(max_length(R, actions.values, actions.counts))
