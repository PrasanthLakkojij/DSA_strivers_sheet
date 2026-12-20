class Solution(object):
    def subArrayRanges(self,a):
        c, d, k = 0, 0, 0
        for i in range(len(a)):
            c = a[i]
            d = a[i]
            for j in range(i, len(a)):
                c = min(c, a[j])
                d = max(d, a[j])
                k += abs(c - d)
        return (k)
        