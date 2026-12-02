import advent

from collections import Counter
from itertools import permutations

class Solver(advent.Advent):
    test_data_paths = ("test_data_1", "test_data_2")

    def process_data(self, data):
        return [
            {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}[c] for c in data[0]
        ]

    def program_distance(self, program):
        pos, c = 0, 0
        for p in program:
            pos += (p - c)
            if p <= c:
                pos += 6
            c = p
        return pos

    def part_1(self, program):
        return self.program_distance(program)

    def part_2(self, program):
        counts = Counter(program)
        optimal_order = max(
            permutations(counts.keys()),
            key=self.program_distance
        )
        optimal_program = []
        for c in optimal_order:
            optimal_program.extend([c] * counts[c])
        return self.program_distance(optimal_program)
        
