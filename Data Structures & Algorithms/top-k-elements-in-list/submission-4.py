class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        result =[]
        for num in nums:
            count[num] += 1


        box = [[] for _ in range(len(nums) + 1)]
        for key, val in count.items():
            box[val].append(key)

        for i in range(len(nums), 0, -1):
            for num in box[i]:
             result.append(num)
             if len(result) == k:
                return result
             
        

        
        


        
