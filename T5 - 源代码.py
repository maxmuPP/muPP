class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        key=[]
        num={}
        for i in range(len(s)-9):
            a=s[i:i+10]
            if a in num:
                if num[a]==1:
                    key.append(a)
                num[a]+=1
            else:
                num[a]=1
        return key
