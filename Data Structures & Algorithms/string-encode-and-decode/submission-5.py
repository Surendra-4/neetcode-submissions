class Solution:

    def encode(self, strs: List[str]) -> str:
        parts = []
        for string in strs:
            parts.append(str(len(string)))
            parts.append("#")
            parts.append(string)
        return "".join(parts)

    def decode(self, s: str) -> List[str]:
        dec_str = []
        pointer = 0

        while pointer < len(s):
            delimiter = pointer
            while s[delimiter] != "#":
                delimiter += 1
            length = int(s[pointer:delimiter])
            pointer = delimiter + 1
            dec_str.append(s[pointer: pointer + length])
            pointer += length
        return dec_str