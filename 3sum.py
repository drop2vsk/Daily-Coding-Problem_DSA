"""
Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]] such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.
Notice that the solution set must not contain duplicate triplets.

Example 1:

Input: nums = [-1,0,1,2,-1,-4]
Output: [[-1,-1,2],[-1,0,1]]
Explanation:
nums[0] + nums[1] + nums[2] = (-1) + 0 + 1 = 0.
nums[1] + nums[2] + nums[4] = 0 + 1 + (-1) = 0.
nums[0] + nums[3] + nums[4] = (-1) + 2 + (-1) = 0.
The distinct triplets are [-1,0,1] and [-1,-1,2].
Notice that the order of the output and the order of the triplets does not matter.
Example 2:

Input: nums = [0,1,1]
Output: []
Explanation: The only possible triplet does not sum up to 0.
Example 3:

Input: nums = [0,0,0]
Output: [[0,0,0]]
Explanation: The only possible triplet sums up to 0.


Constraints:

3 <= nums.length <= 3000
-10^5 <= nums[i] <= 10^5
"""


class Solution:
    def brute_force(self, nums):
        total = []
        for i in range(len(nums) - 2):
            for j in range(i + 1, len(nums) - 1):
                for k in range(j + 1, len(nums)):
                    if nums[i] + nums[j] + nums[k] == 0:
                        total.append([nums[i], nums[j], nums[k]])
        return total

    def dummy_function(self, nums):
        total = []
        if len(set(nums)) != 1:
            for i in range(len(nums) - 2):
                for j in range(i + 1, len(nums) - 1):
                    for k in range(j + 1, len(nums)):
                        if nums[i] + nums[j] + nums[k] == 0:
                            total.append([nums[i], nums[j], nums[k]])
                            continue
                return total
            return None
        return [[0, 0, 0]]

    # def threeSum(self, nums: list[int]) -> list[list[int]]:
    #     lenOflist = len(nums)
    #     sorted_list = sorted(nums)
    #     print(sorted_list)
    #     output = set()
    #     for i in range(0, lenOflist - 2):
    #         left = i + 1
    #         right = lenOflist - 1
    #         while left < right:
    #             sum = sorted_list[i] + sorted_list[left] + sorted_list[right]
    #             if sum == 0:
    #                 output.add((sorted_list[i], sorted_list[left], sorted_list[right]))
    #                 break
    #             elif sum > 0:
    #                 right -= 1
    #             else:
    #                 left += 1
    #     result = [list(triplet) for triplet in output]
    #     return result
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        lenOflist = len(nums)
        sorted_list = sorted(nums)
        # print(sorted_list)
        result = []
        for i in range(lenOflist - 2):
            if i > 0 and sorted_list[i] == sorted_list[i - 1]:
                continue
            left = i + 1
            right = lenOflist - 1
            while left < right:
                sum = sorted_list[i] + sorted_list[left] + sorted_list[right]
                if sum == 0:
                    result.append([sorted_list[i], sorted_list[left], sorted_list[right]])
                    while left < right and sorted_list[left] == sorted_list[left + 1]:
                        left += 1
                    while left < right and sorted_list[right] == sorted_list[right - 1]:
                        right -= 1
                    left += 1
                    right -= 1
                elif sum > 0:
                    right -= 1
                else:
                    left += 1
        return result


problem = Solution()
List = [-2, 0, 1, 1, 2]
print(problem.threeSum(List))

List2 = [-1, -1, -1, 0, 0, 0, 1, 2, 2, 3]
print(problem.threeSum(List2))
