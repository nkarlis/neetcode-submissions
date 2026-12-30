class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0
            
        wordList.append(beginWord)
        nei = defaultdict(list)
        for word in wordList:
            for i in range(len(word)):
                pattern = word[:i] + "*" + word[i + 1:]
                nei[pattern].append(word)

        res = 1
        q = deque([beginWord])
        visit = set(beginWord)

        while q:
            for _ in range(len(q)):
                word = q.popleft()
                if word == endWord:
                    return res
                for i in range(len(word)):
                    pattern = word[:i] + "*" + word[i + 1:]
                    for neighbor in nei[pattern]:
                        if neighbor in visit:
                            continue
                        q.append(neighbor)
                        visit.add(neighbor)
            res += 1
        return 0
        