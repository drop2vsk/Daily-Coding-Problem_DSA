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

    def threeSum(self, nums: list[int]) -> list[list[int]]:
        lenOflist = len(nums)
        sorted_list = sorted(nums)
        output = []
        for i in range(lenOflist):
            j, k = i + 1, lenOflist - 1
            while j < k:
                if sorted_list[i] + sorted_list[j] + sorted_list[k] == 0:
                    output.append([sorted_list[i], sorted_list[j], sorted_list[k]])
                    break
                elif sorted_list[j] + sorted_list[k] < 0:
                    j += 1
                else:
                    k -= 1
        return output


problem = Solution()
List = [-1, 0, 1, 2, -1, -4]
print(problem.threeSum(nums=List))
