class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        empty_list = [[] for i in range(len(nums)+1)]
        for n in nums:
            counts[n] = counts.get(n,0) +1
        for n , freq in counts.items():
            empty_list[freq].append(n)
        res =[]
        for i in range(len(empty_list)-1,0,-1):
            for n in empty_list[i]:
                res.append(n)
                if len(res) == k:
                    return res