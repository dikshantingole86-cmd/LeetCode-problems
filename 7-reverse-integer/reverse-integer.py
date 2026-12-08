
class Solution:
    def reverse(self, x: int) -> int:
        # if x>2**31: return 0
        def rev(x, pal=0, flag=0):
            # print(x,pal,flag)
            if x==0:
                return pal
            if x//10 ==0:
                if pal>214748364:
                    return 0
                elif pal==214748364:
                    if flag:
                        if x%10>8:
                            return 0
                    else:
                        if x%10>=8:
                            return 0

            pal=pal*10+x%10
            x//=10
            return rev(x,pal) 

        if (x>=0):
            return rev(x)
        else:
            return -1*rev(-x, flag=1)
        
