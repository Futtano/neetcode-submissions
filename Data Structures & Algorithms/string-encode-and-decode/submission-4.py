class Solution:
    def encode(self, strs: List[str]) -> str:
       return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        i = 0
        out = []
        while i < len(s):
            j = i
            length = 0
            while s[j] != "#":
                length = 10*length + int(s[j])
                j += 1
            j += 1 # consume "#"
            out.append(s[j: j+length]) # append string
            i = j + length # advance i to the next string

        return out