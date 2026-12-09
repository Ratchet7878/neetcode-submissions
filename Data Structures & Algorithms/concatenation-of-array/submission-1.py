class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = []
        curr = 0
        n = len(nums)
        for i in range(n * 2):
            curr = i
            if curr >= n:
                ans.append(nums[i - n])
            else:
                ans.append(nums[i])
        return ans

