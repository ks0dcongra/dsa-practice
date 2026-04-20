# LeetCode 56 - Merge Intervals
# https://leetcode.com/problems/merge-intervals/
#
# Given an array of intervals where intervals[i] = [start_i, end_i],
# merge all overlapping intervals and return an array of non-overlapping intervals.
#
# Example 1:
#   Input:  intervals = [[1,3],[2,6],[8,10],[15,18]]
#   Output: [[1,6],[8,10],[15,18]]
#
# Example 2:
#   Input:  intervals = [[1,4],[4,5]]
#   Output: [[1,5]]
#
# Constraints:
#   1 <= intervals.length <= 10^4
#   intervals[i].length == 2
#   0 <= start_i <= end_i <= 10^4

from typing import List


class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        pass


# Tests
if __name__ == "__main__":
    s = Solution()
    assert s.merge([[1,3],[2,6],[8,10],[15,18]]) == [[1,6],[8,10],[15,18]]
    assert s.merge([[1,4],[4,5]]) == [[1,5]]
    print("All tests passed!")
