class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        freq = {}

        for string in strs:
            key = self.helper(string)
            if key in freq:
                freq[key].append(string)
            else:
                freq[key] = [string]

        return list(freq.values())

    def helper(self, string: str) -> tuple[int, ...]:
        counts = [0] * 26
        for char in string:
            counts[ord(char) - 97] += 1
        return tuple(counts)



