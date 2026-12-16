class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        storage = dict()
        for index, num in enumerate(nums):
            neededVal = target - num
            if neededVal in storage:
                return [storage[neededVal], index]
            storage[num] = index
        return False