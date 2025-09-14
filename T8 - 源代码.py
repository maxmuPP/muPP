import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
            alphanumeric = re.sub(r'[^a-zA-Z0-9]','',s)
            test=alphanumeric.lower()
            text1=list(test)
            text2=[]
            lens=len(test)
            if lens==0:
                return True
            else:
                for i in range(lens):
                    text2.insert(0,text1[i])
                if text1==text2:
                    return True
                else:
                    return False
