class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = {}
        n = len(s)
        wordDict = set(wordDict)
        
        def dfs(i: int) -> bool: # dfs(i) = returns True if s[:i+1] can segmented...
            if i == -1:
                return True
            if i in memo:
                return memo[i]
            
            for word in wordDict:
                start = i - len(word) + 1
                if start >= 0 and s[start:i+1] == word:
                    if dfs(start - 1):
                        memo[i] = True
                        return True

            memo[i] = False
            return False
            
        return dfs(n-1)