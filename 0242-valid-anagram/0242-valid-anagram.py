class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        s_freq = {}
        t_freq = {}
        for p,q in zip(s,t):
            s_freq[p] = s_freq.get(p, 0) + 1
            t_freq[q] = t_freq.get(q, 0) + 1
        
        return s_freq == t_freq