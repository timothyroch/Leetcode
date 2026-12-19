class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s)<len(t):
            return ""

        count, window = {}, {}
        for ch in t:
            count[ch] = 1+count.get(ch, 0)
        res, resLen = [-1, -1], float("inf")
        have, need = 0, len(count)
        l=0
        for r in range(len(s)):
            ch = s[r]
            if ch in t:
                window[ch] = 1+window.get(ch, 0)
                if window[ch]==count[ch]:
                    have+=1
                while have==need:
                    if (r-l+1)<resLen:
                        resLen=r-l+1
                        res = [l, r]
                    nc = s[l]
                    if nc in t:
                        window[nc]-=1
                    
                        if window[nc]<count[nc]:
                            have-=1
                    l+=1
        l, r = res
        return s[l:r+1] if resLen!=float("inf") else ""

