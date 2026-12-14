class Solution(object):
    def findContentChildren(self, g, s):
        i=0
        j=0
        s.sort()
        g.sort()
        while i<len(g) and j<len(s):
            if g[i]<=s[j]:
                i+=1
                j+=1
            else:
                j+=1
        return i