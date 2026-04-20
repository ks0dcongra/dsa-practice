# LeetCode 57 - Insert Interval
# https://leetcode.com/problems/insert-interval/
#
# Given an array of non-overlapping intervals sorted by start time,
# insert a new interval and merge if necessary.
#
# Example 1:
#   Input:  intervals = [[1,3],[6,9]], newInterval = [2,5]
#   Output: [[1,5],[6,9]]
#
# Example 2:
#   Input:  intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]], newInterval = [4,8]
#   Output: [[1,2],[3,10],[12,16]]
#
# Constraints:
#   0 <= intervals.length <= 10^4
#   intervals[i].length == 2
#   0 <= start_i <= end_i <= 10^5
#   intervals is sorted by start_i in ascending order
#   newInterval.length == 2

from typing import List


class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        pass


# Tests
if __name__ == "__main__":
    s = Solution()
    assert s.insert([[1,3],[6,9]], [2,5]) == [[1,5],[6,9]]
    assert s.insert([[1,2],[3,5],[6,7],[8,10],[12,16]], [4,8]) == [[1,2],[3,10],[12,16]]
    assert s.insert([], [5,7]) == [[5,7]]
    print("All tests passed!")
