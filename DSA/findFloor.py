class Solution:
    def findFloor(self, nums, target):
        low = 0
        high = len(nums) - 1
        if target < nums[low]:
            return -1
        while low <= high:
            mid = (high + low) // 2
            if nums[mid] <= target:
                low = mid + 1
            else:
                high = mid - 1
        return high

print(Solution().findFloor([3, 3, 4, 5, 6, 6, 8], 4)) #output: 2
print(Solution().findFloor([1, 2, 8, 10, 10, 12, 19], 5)) #output: 1