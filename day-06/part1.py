import argparse


INF = float('inf')


def max_depth_bfs(start_node: int, edges: dict[int, list[int]], max_depth: int) -> int:
  queue = [(start_node, 0)]
  visited = set()
  worst_distance = 0
  
  while len(queue) > 0:
    node, depth = queue.pop(0)
    worst_distance = max(worst_distance, depth)
    
    if worst_distance >= max_depth:
      return None
    
    for neighbor in edges[node]:
      if neighbor not in visited:
        queue.append((neighbor, depth + 1))
        visited.add(neighbor)
  
  return worst_distance


def find_center_node(edges: dict[int, list[int]], verbose: bool = False) -> tuple[int, int]:
  best_node = None
  best_max = INF
  
  for node in edges.keys():
    if verbose:
      print(f"BFS search for {node}")
    worst_distance = max_depth_bfs(node, edges, best_max)
    
    if worst_distance is not None:
      if verbose:
        print(f"Max distance from {node} is {worst_distance}, new best")
      best_max = worst_distance
      best_node = node
    elif verbose:
      print(f"Early cancel, at least one distance greater than {best_max}")
  
  return best_node, best_max
    

if __name__ == "__main__":
  parser = argparse.ArgumentParser("find-middle")
  parser.add_argument("filename", help="Input file")
  parser.add_argument("-v", "--verbose", action="store_true", help="Verbose printing")
  args = parser.parse_args()

  edges: dict[int, list[int]] = {}
  
  with open(args.filename) as f:
    for line in f.readlines():
      src, rest = line.strip().split("-")
      src = int(src)
      all_dst = list(map(int, rest.split(",")))
      
      if src not in edges:
        edges[src] = []

      edges[src] += all_dst
      
      for dst in all_dst:
        if dst not in edges:
          edges[dst] = []
        
        edges[dst].append(src)

  best_node, best_max = find_center_node(edges, verbose=args.verbose)
  print(f"Node {best_node} had the lowest max distance of {best_max} making it the center node")
