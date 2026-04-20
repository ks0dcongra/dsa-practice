# LeetCode 435 - Non-overlapping Intervals
# https://leetcode.com/problems/non-overlapping-intervals/
#
# Given an array of intervals, return the minimum number of intervals
# you need to remove to make the rest non-overlapping.
#
# Example 1:
#   Input:  intervals = [[1,2],[2,3],[3,4],[1,3]]
#   Output: 1  (remove [1,3])
#
# Example 2:
#   Input:  intervals = [[1,2],[1,2],[1,2]]
#   Output: 2
#
# Example 3:
#   Input:  intervals = [[1,2],[2,3]]
#   Output: 0
#
# Constraints:
#   1 <= intervals.length <= 10^5
#   intervals[i].length == 2
#   -5 * 10^4 <= start_i < end_i <= 5 * 10^4

from typing import List


class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        pass


# Tests
if __name__ == "__main__":
    s = Solution()
    assert s.eraseOverlapIntervals([[1,2],[2,3],[3,4],[1,3]]) == 1
    assert s.eraseOverlapIntervals([[1,2],[1,2],[1,2]]) == 2
    assert s.eraseOverlapIntervals([[1,2],[2,3]]) == 0
    print("All tests passed!")
