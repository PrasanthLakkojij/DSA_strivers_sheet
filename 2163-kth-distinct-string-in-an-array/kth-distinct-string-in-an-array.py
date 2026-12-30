class Solution(object):
    def kthDistinct(self,a,k):
        c=[]
        for i in a:
            if(a.count(i)>=2):
                continue
            else:
                c.append(i)
        if(len(c)<k):
            return ""
        else:
            return (c[k-1])


        
        