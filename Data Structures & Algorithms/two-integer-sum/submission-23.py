class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
            storage = dict()
            for numIndex, num in enumerate(nums):
                value = target - num
                if value in storage:
                    return [storage[value], numIndex ]
                storage[num] = numIndex
