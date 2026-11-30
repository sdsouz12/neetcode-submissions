class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        result= []



        for i,curr in enumerate(intervals):
            # does curr come before new
            if curr[1] < newInterval[0]:
                result.append(curr)
            # does new come befre curr    
            elif newInterval[1] < curr[0]:
                result.append(newInterval)
                return result + intervals[i:]
            else:
                # merge
                newInterval = [
                    min(curr[0],newInterval[0]),
                    max(curr[1],newInterval[1])
                ]
        result.append(newInterval)
        return result

