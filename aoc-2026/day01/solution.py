from collections import Counter
from functools import reduce
import operator

input = open("input.txt").read()
numbers = list(map(int, input.split()))

counter = Counter(numbers).most_common()
part1 = reduce(operator.mul, (id for id, _count in counter[:3]))
part2 = reduce(operator.mul, (id for id, _count in counter[-3:]))

print(part1)
print(part2)
