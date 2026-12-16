class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        result =[]
        for num in nums:
            count[num] += 1


        

        new = sorted(count, key = lambda x:count[x])

        while len(result) < k:
            result.append(new.pop())
        return result


        
