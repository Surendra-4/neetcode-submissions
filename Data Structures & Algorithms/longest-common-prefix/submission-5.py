class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        first = strs[0]
        cut = 0

        for i in range(len(first)):
            for string in strs[1:]:
                if i >= len(string) or string[i] != first[i]:
                    return first[:cut]
            cut += 1

        return first[:cut]