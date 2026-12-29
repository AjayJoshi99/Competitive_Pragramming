class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        visited = [0]*26

        for char in s : 
            visited[ord(char)-97] += 1

        for char in t : 
            visited[ord(char)-97] -= 1

        
        return True if not any(visited) else False