class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anag_dict = {}
        for string in strs:
            x = "".join(sorted(string))
            if x in anag_dict:
                anag_dict[x].append(string)
            else:
                anag_dict[x] = [string]

        return list(anag_dict.values())