class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        wordGroups = defaultdict(list)
        result = []


        for word in strs:
            count = [0] * 26
            for c in word:
                count[ord(c)- ord('a')] += 1

            key = tuple(count)

            wordGroups[key].append(word)

        

        
        for value in wordGroups.values():
            result.append(value)

        return result
            
            



        