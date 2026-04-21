# LeetCode 33 - Search in Rotated Sorted Array
# https://leetcode.com/problems/search-in-rotated-sorted-array/
#
# There is an integer array nums sorted in ascending order (with distinct values).
# Prior to being passed to your function, nums is possibly rotated at an unknown pivot index k.
# Given the array nums after the possible rotation and an integer target,
# return the index of target if it is in nums, or -1 if it is not in nums.
#
# You must write an algorithm with O(log n) runtime complexity.
#
# Example 1:
#   Input:  nums = [4,5,6,7,0,1,2], target = 0
#   Output: 4
#
# Example 2:
#   Input:  nums = [4,5,6,7,0,1,2], target = 3
#   Output: -1
#
# Example 3:
#   Input:  nums = [1], target = 0
#   Output: -1
#
# Constraints:
#   1 <= nums.length <= 5000
#   -10^4 <= nums[i] <= 10^4
#   All values of nums are unique.
#   nums is an ascending array that is possibly rotated.
#   -10^4 <= target <= 10^4

from typing import List

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        s = 0
        l = len(nums) - 1
        while s <= l:
            mid = (s + l) // 2
            if nums[mid] == target:
                return mid
            # 判斷左半是否有序？
            if nums[s] <= nums[mid]:
                # 左半有序，判斷 target 在不在左半範圍內
                if nums[s] <= target < nums[mid]:
                    l = mid - 1  # 往左
                else:
                    s = mid + 1  # 往右
            else:
                # 右半有序，判斷 target 在不在右半範圍內
                # 你來填這段

        return -1

# Tests
if __name__ == "__main__":
    s = Solution()
    assert s.search([4,5,6,7,0,1,2], 0) == 4
    assert s.search([4,5,6,7,0,1,2], 3) == -1
    assert s.search([1], 0) == -1
    assert s.search([1], 1) == 0
    print("All tests passed!")
