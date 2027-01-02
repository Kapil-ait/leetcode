class Solution(object):
    def secondHighest(self, s):
        r = []
        for i in s:
            if i.isdigit():
                r.append(int(i))
              

        r = sorted(set(r), reverse=True)

        if len(r) >= 2:
            return r[1]
        return -1