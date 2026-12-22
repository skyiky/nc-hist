class Solution:
            # dfs("10")                      # returns 0 + 1 = 1  (flows UP)
            # ├── take "1"  → dfs("0")       # returns 0          (base case: leading '0')
            # └── take "10" → dfs("")        # returns 1          (base case: empty string)
     def numDecodings(self, s: str) -> int:
        memo = {}
        n = len(s)

        # Returns number of ways to decode s[i:]
        def dfs(i: int) -> int:
            if i == n:          # reached end cleanly -> 1 valid decoding
                return 1
            if s[i] == "0":     # leading zero -> dead end (0 ways)
                return 0
            if i in memo:
                return memo[i]

            # Case 1: take 1 digit (always valid since s[i] != "0")
            ways = dfs(i + 1)

            # Case 2: take 2 digits (valid if between 10 and 26)
            if i + 1 < n and 10 <= int(s[i : i + 2]) <= 26:
                ways += dfs(i + 2)

            memo[i] = ways
            return ways

        return dfs(0)


            
        
            
