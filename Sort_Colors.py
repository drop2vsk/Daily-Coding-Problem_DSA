"""
75. Sort Colors
Medium
Topics
premium lock icon
Companies
Hint
Given an array nums with n objects colored red, white, or blue, sort them in-place so that objects of the same color are adjacent, with the colors in the order red, white, and blue.

We will use the integers 0, 1, and 2 to represent the color red, white, and blue, respectively.

You must solve this problem without using the library's sort function.



Example 1:

Input: nums = [2,0,2,1,1,0]
Output: [0,0,1,1,2,2]
Example 2:

Input: nums = [2,0,1]
Output: [0,1,2]


Constraints:

n == nums.length
1 <= n <= 300
nums[i] is either 0, 1, or 2.


Follow up: Could you come up with a one-pass algorithm using only constant extra space?
"""


class Solution:
    def sortColors(self, nums):
        """
        Do not return anything, modify nums in-place instead.
        """
        pass

    def my_approch(self, nums):
        print(nums)
        sort_nums = nums
        left = 0
        right = len(sort_nums) - 1
        while left < right:
            if sort_nums[left] > sort_nums[right]:
                sort_nums[left], sort_nums[right] = sort_nums[right], sort_nums[left]
            else:
                left += 1
                right -= 1
                continue
            left += 1
            right -= 1
        return sort_nums

    def my_approch_2(self, nums):
        print(nums)
        sort_nums = nums
        left = 0
        right = len(sort_nums) - 1
        while left < right:
            if sort_nums[left] > sort_nums[right]:
                temp = sort_nums[right]
                sort_nums[right] = sort_nums[left]
                sort_nums[left] = temp
                left += 1
                right -= 1
            else:
                left += 1
                right -= 1
        return sort_nums

    def brute_force(self, nums):
        sort_nums = nums
        count_zero = 0
        count_one = 0
        count_two = 0
        for i in range(len(sort_nums)):
            if sort_nums[i] == 0:
                count_zero += 1
            elif sort_nums[i] == 1:
                count_one += 1
            else:
                count_two += 1
        point = 0
        while count_zero > 0:
            sort_nums[point] = 0
            point += 1
            count_zero -= 1
        while count_one > 0:
            sort_nums[point] = 1
            point += 1
            count_one -= 1
        while count_two > 0:
            sort_nums[point] = 2
            point += 1
            count_two -= 1
        return sort_nums


problem = Solution()
print(problem.my_approch([2, 2, 0, 1, 1, 0]))
print(problem.my_approch_2([2, 2, 0, 1, 1, 0]))
print(problem.brute_force([2, 2, 0, 1, 1, 0]))
