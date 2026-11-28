class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        

        first_last = defaultdict(lambda : [len(s), -1])

        for i, char in enumerate(s) :
            first_last[char][0] = min(first_last[char][0], i)
            first_last[char][1] = max(first_last[char][1], i)

        print(dict(first_last))

        start = 0
        end = 0
        result = []

        for i, char in enumerate(s) :
            end = max(end, first_last[char][1])
            if i == end :
                print(f"New partition triggerred: {start, end, i, char =}")
                result.append(end - start + 1)
                start = i + 1
                end = first_last[char][1]                         

        return result
                                       