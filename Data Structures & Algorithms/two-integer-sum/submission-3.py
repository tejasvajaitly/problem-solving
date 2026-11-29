class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        res = []

        for i, n in enumerate(nums):
            if n in hashmap:
                hashmap[n].append(i)
            else:
                hashmap[n] = [i]
        
        for i, n in enumerate(nums):
            tofind = target - n

            if tofind in hashmap:
                for mapindex in hashmap[tofind]:
                    if mapindex != i:
                        res.append(i)
                        res.append(mapindex)
                        res.sort()
                        return res



        