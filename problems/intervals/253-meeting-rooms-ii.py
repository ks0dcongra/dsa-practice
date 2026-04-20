# LeetCode 253 - Meeting Rooms II (Premium)
# https://leetcode.com/problems/meeting-rooms-ii/
#
# Given an array of meeting time intervals, return the minimum number
# of conference rooms required.
#
# Example 1:
#   Input:  intervals = [[0,30],[5,10],[15,20]]
#   Output: 2
#
# Example 2:
#   Input:  intervals = [[7,10],[2,4]]
#   Output: 1
#
# Constraints:
#   1 <= intervals.length <= 10^4
#   0 <= start_i < end_i <= 10^6

from typing import List


class Solution:
    def minMeetingRooms(self, intervals: List[List[int]]) -> int:
        pass


# Tests
if __name__ == "__main__":
    s = Solution()
    assert s.minMeetingRooms([[0,30],[5,10],[15,20]]) == 2
    assert s.minMeetingRooms([[7,10],[2,4]]) == 1
    print("All tests passed!")
