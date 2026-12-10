class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        scount = {}
        tcount = {}

        for i in s:
            scount[i] = scount.get(i, 0) + 1

        for i in t:
            tcount[i] = tcount.get(i, 0) + 1

        return scount == tcount
