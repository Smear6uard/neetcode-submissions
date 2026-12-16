class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        storage = dict()
        for string in strs:
            sortedString = sorted(string)
            joinedString = "".join(sortedString)
            if joinedString in storage:
                storage[joinedString].append(string)
            else:
                storage[joinedString] = [string]
        return list(storage.values())