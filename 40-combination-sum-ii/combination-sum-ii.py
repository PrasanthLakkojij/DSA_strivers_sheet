class Solution(object):
    def combinationSum2(self,a, target):
        a.sort()
        ans = []
        def b(i,c,s):
            if s == target:
                ans.append(c)
                return
            if s > target:
                return
            for j in range(i,len(a)):
                if j > i and a[j] == a[j-1]:
                    continue
                if s+a[j] > target:
                    break
                b(j+1,c+[a[j]],s+a[j])
        b(0,[],0)
        return (ans)


