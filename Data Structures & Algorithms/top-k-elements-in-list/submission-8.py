class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # count of each number
        count = {}

        for num in nums:
            count[num] = count.get(num, 0) + 1
        # {1: 1, 2: 2, 3: 3}

        # put them into buckets where index(count) 

        buckets = [[] for _ in range(len(nums) + 1)]

        for num, freq in count.items():
            buckets[freq].append(num)
        # [[], [1], [2], [3], [], [], []]

        # return the k most frequent

        res = []

        for i in range(len(buckets) -1, -1, -1):
            for num in buckets[i]:
                res.append(num)
                if len(res) == k:
                    return res
        # [3,2]

        

            
            


        

        