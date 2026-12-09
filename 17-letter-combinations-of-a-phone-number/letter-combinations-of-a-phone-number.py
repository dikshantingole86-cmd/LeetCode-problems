class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        n = len(digits)
        def combo(digit, array=[""]):
            if digit=="":
                return array
            
            temparr=[]
            
            if digit[0]=='2':
                for ltr in array:
                    temparr+= [ltr+"a",ltr+"b",ltr+"c"]
            if digit[0]=='3':
                for ltr in array:
                    temparr+= [ltr+"d",ltr+"e",ltr+"f"]
            if digit[0]=='4':
                for ltr in array:
                    temparr+= [ltr+"g",ltr+"h",ltr+"i"]
            if digit[0]=='5':
                for ltr in array:
                    temparr+= [ltr+"j",ltr+"k",ltr+"l"]
            if digit[0]=='6':
                for ltr in array:
                    temparr+= [ltr+"m",ltr+"n",ltr+"o"]
            if digit[0]=='7':
                for ltr in array:
                    temparr+= [ltr+"p",ltr+"q",ltr+"r",ltr+"s"]
            if digit[0]=='8':
                for ltr in array:
                    temparr+= [ltr+"t",ltr+"u",ltr+"v"]
            if digit[0]=='9':
                for ltr in array:
                    temparr+= [ltr+"w",ltr+"x",ltr+"y",ltr+"z"]
            
            # print(ltr, temparr)
                      
            return combo(digit[1:],temparr)
        
        
        return combo(digits)