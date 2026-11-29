class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        empty_list = [[] for i in range(len(nums)+1)] # we are creating a list of empty sub lists that would contain the numbers according to frequency like 10 and 30 appear 2 times and 40 appear 1 times both are at index 1 and 2[],[40],[10,30],[]
        for n in nums:
            counts[n] = counts.get(n,0) +1 # .get is used to get the key from the dictionary like {10:1 , 20:2} it gets n from dict if present add 1 to its frequency else it would give 0 to that and +1 so the n would be 1 times.
        for n , freq in counts.items():
            empty_list[freq].append(n) # .items collect key value pair of dict n is key and freq is value so in empty list it append the key at the frequecy of that list.
        res =[]
        for i in range(len(empty_list)-1,0,-1):
            for n in empty_list[i]: # it iterates from last append the result from empty list items it skips the list with 0 items.
                res.append(n)
                if len(res) == k: # if len of result list = k it return resutl
                    return res