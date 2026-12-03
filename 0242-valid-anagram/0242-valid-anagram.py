class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return sorted(s) == sorted(t)
        #using sorting which gives O(n**2) Space Complexity but O(1) Time complexity  
        return sorted(s) == sorted(t)
        #using the Counter function
        return Counter(s) == Counter(t)
        # Using hashmaps which uses Space Complexity of O(S + T) and time Complexity of O(S + T) as well. Where S = String1  and T = String2
        if len(s) != len(t):
            return False
        countS, countT = {}, {}
        for i in range(len(s)):
            countS[s[i]] = 1 + countS.get(s[i], 0)
            countT[t[i]] = 1 + countT.get(t[i], 0)
        for c in countS:
            if countS[c] != countT.get(c, 0):
                return False
        return True