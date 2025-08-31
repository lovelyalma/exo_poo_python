class TwoSum:
    def find_pair(self, nums, target):
        lookup = {}
        for i, num in enumerate(nums):
            if target - num in lookup:
                return lookup[target - num], i
            lookup[num] = i

print(TwoSum().find_pair([10,20,10,40,50,60,70], 50))  
