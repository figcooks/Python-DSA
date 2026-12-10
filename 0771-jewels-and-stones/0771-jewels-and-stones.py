class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        # O (n + m) Using Set
        s = set(jewels)
        count = 0

        for stone in stones:
            if stone in s:
                count += 1
            
        return count

        # O( n * m) Using brute force normal method
        # count = 0
        # for stone in stones:
        #     if stone in jewels:
        #         count += 1 

        # return count    
