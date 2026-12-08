class Solution:
    def romanToInt(self, s: str) -> int:
        t = s[::-1]
        num=0
        # print(t)
        for i in range(len(t)):
            if t[i] =='I':
                if i>0 and (t[i-1]=='X' or t[i-1]=='V'):
                    num-=1
                else:
                    num+=1
            if t[i] =='V':
                num+=5
            if t[i] =='X':
                if i>0 and (t[i-1]=='C' or t[i-1]=='L'):
                    num-=10
                else:
                    num+=10
            if t[i] =='L':
                num+=50
            if t[i] =='C':
                if i>0 and (t[i-1]=='M' or t[i-1]=='D'):
                    num-=100
                else:
                    num+=100
            if t[i] =='D':
                num+=500
            if t[i] =='M':
                num+=1000
            # print(num)

        return num
