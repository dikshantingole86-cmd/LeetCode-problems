class Solution:
    def intToRoman(self, num: int) -> str:
        strarr=""
        dig = 3
        while dig>=0:
            x = num//(10**dig)
            if dig==3:
                strarr+="M"*x
            elif dig==2:
                if x<4:
                    strarr+="C"*x
                elif x==4:
                    strarr+="CD"
                elif x<9:
                    strarr+="D"+"C"*(x-5)
                else:
                    strarr+="CM"
            elif dig==1:
                if x<4:
                    strarr+="X"*x
                elif x==4:
                    strarr+="XL"
                elif x<9:
                    strarr+="L"+"X"*(x-5)
                else:
                    strarr+="XC"
            else:
                if x<4:
                    strarr+="I"*x
                elif x==4:
                    strarr+="IV"
                elif x<9:
                    strarr+="V"+"I"*(x-5)
                else:
                    strarr+="IX"
            # print(strarr)
            num%=10**dig
            dig-=1
        
        return strarr


