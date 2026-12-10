class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        hash = [0]*201
        result=[]
        k=0
        min=0
        for i in nums:
            if hash[i+100]==0:
                hash[i+100]=1
                result.append(i)
                if k==0: min=i
                k+=1
                i=0
        l=0
        for i in range(len(hash)):
            if hash[i]==1:
                nums[l] = i - 100
                l+=1
            
        return k
