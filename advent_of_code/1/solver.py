from collections import Counter
from functools import reduce
from operator import mul

import advent


class Solver(advent.Advent):
	def process_data(self, data):
		return [int(i[0]) for i in Counter(data).most_common()]

	def part_1(self, data):
		return reduce(mul, data[:3])

	def part_2(self, data):
		return reduce(mul, data[-3:])
