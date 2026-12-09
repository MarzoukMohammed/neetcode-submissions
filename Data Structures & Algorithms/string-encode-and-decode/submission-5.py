class Solution:

    def encode(self, strs: List[str]) -> str:
        return "🏁".join(strs) + str(int(len(strs) == 0))

    def decode(self, s: str) -> List[str]:
        if s[-1] == '1' : return []
        return s[:-1].split("🏁")
