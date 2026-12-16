class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        storage = dict()
        sortedList = []
        for num in nums:
            storage[num] = storage.get(num, 0)+1
        sortedStorage = sorted(storage.items(), key = lambda x:x[1], reverse = True)
        for i in range(k):
            sortedList.append(sortedStorage[i][0])
        return sortedList

        