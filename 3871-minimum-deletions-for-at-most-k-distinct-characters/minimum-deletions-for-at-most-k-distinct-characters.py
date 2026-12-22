class Solution(object):
    def minDeletion(self,s,k):
        from collections import Counter
        a = sorted(Counter(s).values())
        c = 0
        while len(a) > k:
            c += a.pop(0)
        return(c) 
        