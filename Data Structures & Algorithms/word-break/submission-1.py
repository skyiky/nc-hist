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
            
            result = False
            for word in wordDict:
                if s.endswith(word, 0, i+1) and dfs(i - len(word)):
                    return True

            memo[i] = result
            return result
            
        
        return dfs(n-1)