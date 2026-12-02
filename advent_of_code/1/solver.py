import advent

from collections import Counter
from functools import reduce

class Solver(advent.Advent):
    def process_data(self, data):
        return list(map(int, data))

    def part_1(self, data):
        return reduce(lambda x, y: x * y[0], Counter(data).most_common(3), 1)

    def part_2(self, data):
        return reduce(lambda x, y: x * y[0], Counter(data).most_common()[-3:], 1)
