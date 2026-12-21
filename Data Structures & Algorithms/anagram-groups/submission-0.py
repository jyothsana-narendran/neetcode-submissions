class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #for all the strings, find their frequency list 
        freqs = [[0] * 26 for i in range(len(strs))]
        for i in range(len(strs)):
            for j in range(len(strs[i])):
                freqs[i][ord(strs[i][j]) - ord('a')] += 1

        tuple_list = [tuple(arr) for arr in freqs]
        groups = {}
        for i in range(len(tuple_list)):
           groups.setdefault(tuple_list[i], []).append(strs[i])
        return list(groups.values())
