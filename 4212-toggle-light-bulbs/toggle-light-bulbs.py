class Solution(object):
    def toggleLightBulbs(self, bulbs):
        s = set()
        for bulb in bulbs:
            if bulb in s:
                s.remove(bulb)
            else:
                s.add(bulb)
        return sorted(s)