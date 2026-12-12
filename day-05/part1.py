import argparse
from typing import Callable


def parse_op(op: str) -> Callable[int, int]:
  # strip [ ]
  op = op[1:-1]
  
  if op == "oct":
    return lambda v: int(oct(v)[2:])

  if op == "bksp":
    return lambda v: int(str(v)[:-1] or "0")
  
  if "->" in op:
    a, b = op.split("->")
    return lambda v: int(str(v).replace(a, b))

  if "/" in op:
    a = int(op[1:])
    return lambda v: v // a

  if "*" in op:
    a = int(op[1:])
    return lambda v: v * a

  return lambda v: int(str(v) + op)
    


def backtracking(ops: list[Callable[int, int]], value: int, depth: int, result: list[int]):
  if depth <= 0:
    result.append(value)
    return
  
  for op in ops:
    backtracking(ops, op(value), depth - 1, result)


if __name__ == "__main__":
  parser = argparse.ArgumentParser("fancy-microwave-solver")
  parser.add_argument("filename", help="Input file")
  parser.add_argument("-v", "--verbose", action="store_true", help="Verbose printing")
  args = parser.parse_args()
  
  
  with open(args.filename) as f:
    ops = [parse_op(op.strip()) for op in f.read().split()]
  
  
  results = []
  backtracking(ops, 0, 3, results)
  print(sum(set(results)))
