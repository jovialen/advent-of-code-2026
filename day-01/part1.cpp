#include <unordered_map>
#include <vector>
#include <iostream>
#include <fstream>
#include <algorithm>

std::vector<int> parse_input() {
  std::fstream file("input.txt");
  std::vector<int> parsed;

  int a;
  while (file >> a) {
    parsed.push_back(a);
  }

  return parsed;
}

int main() {
  std::vector<int> input = parse_input();

  std::unordered_map<int, int> count;
  for (auto a : input) {
    if (count.find(a) == count.end()) {
      count[a] = 0;
    }

    count[a] += 1;
  }

  using pair = std::pair<int, int>;
  std::vector<pair> unique_counts(count.begin(), count.end());

  auto cmp = [](const pair& a, const pair& b) {
    return a.second < b.second;
  };

  std::make_heap(unique_counts.begin(), unique_counts.end(), cmp);

  int prod = 1;
  for (int i = 0; i < 3; i++) {
    auto pair = unique_counts.front();
    auto id = pair.first;
    auto freq = pair.second;

    std::pop_heap(unique_counts.begin(), unique_counts.end(), cmp);
    unique_counts.pop_back();

    std::cout << id << ": " << freq << std::endl;
    prod *= id;
  }

  std::cout << prod << std::endl;
}