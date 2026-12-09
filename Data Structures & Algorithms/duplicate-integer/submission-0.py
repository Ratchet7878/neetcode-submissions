class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #using two pointer approach with sorting
        nums.sort()
        for i in range(len(nums) - 1):
            if nums[i] == nums[i + 1]:
                return True

        return False