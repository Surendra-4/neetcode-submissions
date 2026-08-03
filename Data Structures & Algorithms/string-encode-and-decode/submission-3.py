class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        for i in range(len(strs) - 1, -1, -1):
            encoded_str = encoded_str + "π" + strs[i]
        return encoded_str

    def decode(self, s: str) -> List[str]:
        decoded_str = []
        s = s.split("π")
        for i in range(len(s) - 1, 0, -1):
            decoded_str.append(s[i])
        return decoded_str