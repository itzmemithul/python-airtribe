class Solution:
    def swap(self, nums, i, j):
        temp = nums[i]
        nums[i] = nums[j]
        nums[j] = temp
    def sortedSquares(self, nums: list[int]) -> list[int]:
        squares = [x**2 for x in nums]
        left = 0
        right = len(squares) - 1
        while left < right:
            if squares[left] > squares[right]:
                self.swap(squares, left, right)
                left += 1
            elif squares[left] < squares[right]:
                self.swap(squares, right, left)
                right -= 1
            else:
                left += 1
                right -= 1
        return squares

nums = [-4,-1,0,3,10]
print(Solution().sortedSquares(nums)) # output: [0,1,9,16,100]