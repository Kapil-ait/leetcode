class Solution(object):
    def arrayStringsAreEqual(self, word1, word2):
        s=""
        m=""
        for i in range(len(word1)):
            s+=word1[i]
        for j in range(len(word2)):
            m+=word2[j]
        if s==m:
            return True
        return False

        