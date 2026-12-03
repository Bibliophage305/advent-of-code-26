from itertools import combinations

import advent


class Solver(advent.Advent):
	test_data_paths = ["test_data_1", "test_data_2"]

	def process_data(self, data):
		return {(r, c) for r, row in enumerate(data) for c, cell in enumerate(row) if cell == "#"}

	def squares_count(self, trees, allow_non_axis_aligned):
		squares = 0
		for (r1, c1), (r2, c2) in combinations(trees, 2):
			if not allow_non_axis_aligned and r1 != r2 and c1 != c2:
				continue
			for perpendicular in [(c2 - c1, r1 - r2), (c1 - c2, r2 - r1)]:
				r3, c3 = r1 + perpendicular[0], c1 + perpendicular[1]
				r4, c4 = r2 + perpendicular[0], c2 + perpendicular[1]
				if (r3, c3) in trees and (r4, c4) in trees:
					squares += 1
		return squares // 4

	def part_1(self, trees):
		return self.squares_count(trees, allow_non_axis_aligned=False)

	def part_2(self, trees):
		return self.squares_count(trees, allow_non_axis_aligned=True)
