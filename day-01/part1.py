import numpy as np
import argparse
from math import prod

parser = argparse.ArgumentParser("id counter")
parser.add_argument("file", type=str, help="file with ids")
args = parser.parse_args()

with open(args.file) as f:
  lines = np.array(f.read().split())

ids = np.unique_counts(lines)
order = np.argsort(-ids.counts, kind="stable")

print(np.prod(ids.values[order[:3]].astype(np.int32)))
