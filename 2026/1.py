import math
import sys
from collections import Counter

nums = [int(token) for token in sys.stdin.read().split()]
most_common_three = [num for num, _ in Counter(nums).most_common(3)]
least_common_three = [num for num, _ in Counter(nums).most_common()[:-4:-1]]
print(math.prod(most_common_three))
print(math.prod(least_common_three))