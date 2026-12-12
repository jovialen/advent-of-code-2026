import argparse
from functools import lru_cache


T = "#"
S = "."


def next_tree(m, x, y, same_line: bool = False) -> tuple[int, int]:
  idx = m[y][x + 1:].find(T)
  
  if idx != -1 or same_line:
    return (idx + x + 1, y) if idx != -1 else None
  
  for ny in range(y + 1, len(m)):
    if pos := next_tree(m, -1, ny, same_line=True):
      return pos
  
  return None


def square_count(m: str, verbose: bool = False) -> int:
  pos = -1, 0
  count = 0
  
  while pos := next_tree(m, pos[0], pos[1]):
    if verbose:
      print(f"Checking for squares from {pos}")
    corner = pos
    
    while corner := next_tree(m, corner[0], corner[1], same_line=True):
      x, y = pos
      size = corner[0] - pos[0]
      
      if y + size >= len(m):
        break
      
      if m[y + size][x] == T and m[y + size][x + size] == T:
        count += 1
        
        if verbose:
          print(f"Found square ({x},{y}), ({x + size},{y}), ({x},{y + size}), ({x + size},{y + size})")
  
  return count


if __name__ == "__main__":
  parser = argparse.ArgumentParser("square-counter")
  parser.add_argument("file", help="Input file")
  parser.add_argument('-v', '--verbose', action="store_true", help="Verbose")
  args = parser.parse_args()
  
  
  with open(args.file) as f:
    maps = [m for m in f.read().split("\n\n")]
  
  
  for i, m in enumerate(maps):
    if args.verbose:
      print("=" * 10, f"Square {i}", "="*10, "\n")
      print("Map:")
      print(m)
    
    count = square_count(m.split("\n"), verbose=args.verbose)
    print(f"Square count: {count}")