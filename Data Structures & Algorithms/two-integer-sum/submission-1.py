class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ref_set = set(nums)
        ref_dict = dict()

        for i in range(len(nums)):
            ref_dict[nums[i]] = i

        for j in range(len(nums)):
            if target - nums[j] in ref_set and j != ref_dict[target - nums[j]]:
                return [j, ref_dict[target - nums[j]]]
        return []
        