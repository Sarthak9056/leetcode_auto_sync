from collections import Counter

class Solution:
    def findSubstring(self, s: str, words: list[str]) -> list[int]:
        if not s or not words:
            return []
        w = len(words[0])
        num = len(words)
        total = w * num
        target = Counter(words)
        n = len(s)
        res = []

        for offset in range(w):                      # every alignment
            left = offset
            count = Counter()
            for right in range(offset, n - w + 1, w):  # step by one word
                word = s[right:right + w]
                count[word] += 1
                # shrink until every word is within its allowance
                while count[word] > target[word]:
                    lw = s[left:left + w]
                    count[lw] -= 1
                    if count[lw] == 0:
                        del count[lw]
                    left += w
                # window holds exactly `num` words -> a valid concatenation
                if right - left + w == total:
                    res.append(left)
                    lw = s[left:left + w]            # slide one word and continue
                    count[lw] -= 1
                    if count[lw] == 0:
                        del count[lw]
                    left += w
        return sorted(res)

