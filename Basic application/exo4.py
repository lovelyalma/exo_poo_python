class Subsets:
    def find_subsets(self, nums):
        res = [[]]
        for num in nums:
            res += [curr + [num] for curr in res]
        return res

print(Subsets().find_subsets([4, 5, 6]))
