class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        lens=len(s)
        lent=len(t)
        smodel={}
        tmodel={}
        if lens==lent:
            for i in range(lens):
                if s[i] in smodel:
                    if smodel[s[i]]!=t[i]:
                        return False
                else:
                    smodel[s[i]]=t[i]
                if t[i] in tmodel:
                    if tmodel[t[i]]!=s[i]:
                        return False
                else:
                    tmodel[t[i]]=s[i]
            return True
        else:
            return False

