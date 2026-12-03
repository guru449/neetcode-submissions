class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""
        
        target = collections.Counter(t)
        need = len(target)
        source = {}
        l = r = 0

        length = float("inf")
        res = ""
        have = 0
        while r < len(s):
            
            source[s[r]] =  source.get(s[r], 0) + 1

            if s[r] in target and source[s[r]] == target[s[r]]:
                have += 1
         
            while have >= need and l <= r:
              
                if (r-l+1) < length:
                    length = r - l + 1
                    res = s[l:r+1]
                if s[l] in source:
                    source[s[l]] -= 1
                if s[l] in target and source[s[l]] < target[s[l]]:
                    have -= 1
                if s[l] in source and source[s[l]] == 0:
                    del source[s[l]]
                l += 1
            r += 1
        return res
            

