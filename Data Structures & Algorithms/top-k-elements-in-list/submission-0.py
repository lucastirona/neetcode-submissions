class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        freqSort = sorted(freq.items(), key=lambda x: x[1])

        final = []

        for pair in freqSort[-k:]:
            final.append(pair[0])

        return final
