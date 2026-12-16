class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
      if len(s) != len(t):
        return False
      
      mapS = {}
      mapT = {}
      
      for i in range(len(s)):
        mapS[s[i]] = 1 + mapS.get(s[i],0)
        mapT[t[i]] = 1 + mapT.get(t[i],0)
      print(mapS, mapT)

      for s in mapS:
        if mapS[s] != mapT.get(s,0):
            return False
      return True

    


    

    

    






        