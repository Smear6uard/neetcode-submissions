class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        storage = dict()
        for numIndex, num in enumerate(nums):
            neededVal= target-num
            if neededVal in storage:
                return [storage[neededVal], numIndex]
            storage[num] = numIndex
        