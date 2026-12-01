class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
      if len(s) != len(t):
        return False

      slog ={}
      tlog={}
      for i in range(len(s)):
        slog[s[i]] = 1 + slog.get(s[i],0)
        tlog[t[i]] = 1 + tlog.get(t[i],0)
      print(slog,tlog)

      for char in slog:
        if slog[char] != tlog.get(char,0):
            return False
      return True

        

    

    






        