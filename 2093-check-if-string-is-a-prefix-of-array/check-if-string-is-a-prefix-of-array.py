class Solution(object):
    def isPrefixString(self, s, words):
        result = ""
        for i in words:
            result += i
            if result == s:
                return True

        return False