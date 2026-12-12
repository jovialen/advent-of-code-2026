import argparse


def slots_to_instruction(slots: list[str | None]) -> str:
  for slot in range(len(slots)):
    if slots[slot] is None:
      slots[slot] = "?"

  return "".join(slots)


def fill_slots(barcode: str, slots: list[str], verbose: bool = False) -> bool:
  length = len(slots)
  for i, c in enumerate(barcode):
    slot = i % length
    
    if c == "?":
      continue
    
    if slots[slot] is not None:
      if slots[slot] != c:
        if verbose:
          print(f"Instruction {slots_to_instruction(slots)} of length {length} for {barcode} has a conflict for slot {slot} where it must both be {slots[slot]} and {c}")
        return False
    
    slots[slot] = c
  
  return True


def min_instruction(barcode: str, verbose: bool = False) -> str:
  for i in range(1, len(barcode)):
    slots = [None] * i
    
    if fill_slots(barcode, slots, verbose):
      return slots_to_instruction(slots)
  
  return barcode


if __name__ == "__main__":
  parser = argparse.ArgumentParser("barcode-fixer")
  parser.add_argument("filename", help="Input file")
  parser.add_argument("-v", "--verbose", action="store_true", help="Verbose printing")
  args = parser.parse_args()
  
  
  with open(args.filename) as f:
    barcodes = [barcode.strip() for barcode in f.readlines()]
  
  
  S = 0
  
  for barcode in barcodes:
    if args.verbose:
      print("Barcode:", barcode)
    
    instruction = min_instruction(barcode, verbose=args.verbose)
    
    if args.verbose:
      print("Instruction:", instruction)
      print("Instruction length:", len(instruction))
      print()
    
    S += len(instruction)
  
  print("Total cost:", S)
