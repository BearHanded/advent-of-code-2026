from util import assert_equals, file_to_array
from collections import Counter

TEST_INPUT = "01/test_input.txt"
INPUT = "01/input.txt"

def common_multiplied(file):
    ids = [int(i) for i in file_to_array(file)]
    counts = Counter(ids).most_common(3)
    result = counts[0][0] * counts[1][0] * counts[2][0]
    print(f"Result: {result}")
    return result


def least_common_multiplied(file):
    ids = [int(i) for i in file_to_array(file)]
    counts = Counter(ids).most_common()[-3:]
    result = counts[0][0] * counts[1][0] * counts[2][0]
    print(f"Result: {result}")
    return result

# Pt 1
assert_equals(common_multiplied(TEST_INPUT), 186276)
common_multiplied(INPUT)


# Pt 2
assert_equals(least_common_multiplied(TEST_INPUT), 193050)
least_common_multiplied(INPUT)
