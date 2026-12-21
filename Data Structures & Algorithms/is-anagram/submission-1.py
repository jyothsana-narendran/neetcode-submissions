class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sfreq = [0] * 26
        tfreq = [0] * 26

        for i in range (len(s)):
            sfreq[ord(s[i]) - ord('a')] += 1
        for j in range (len(t)):
            tfreq[ord(t[j]) - ord('a')] +=1

        return sfreq == tfreq