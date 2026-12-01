class Solution:
    def hasDuplicate(self,nums:list)->bool:
        duplicates={}

        for i in range(len(nums)):
            duplicates[nums[i]]=duplicates.get(nums[i],0)+1

        
        for num,count in duplicates.items():
            if  count>1:
                return True
            
        return False

