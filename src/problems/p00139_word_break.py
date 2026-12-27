class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        wordDict = set(wordDict)
        dp = [False] * (len(s) + 1)
        dp[0] = True

        while True:
            ndp = [False] * (len(s) + 1)
            for i, state in enumerate(dp):
                if not state:
                    continue
                for word in wordDict:
                    if s[i:].startswith(word):
                        ndp[i + len(word)] = True
            if ndp[len(s)]:
                return True
            if dp == ndp:
                break
            dp = ndp

        return False
