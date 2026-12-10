class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """go through the numbers and get their counts """
        count = {}
        for x in nums:
            count[x] = count.get(x,0) + 1

        # sort the numbres by their count, biggest number first
        sorted_nums = sorted(count, key=lambda x: count[x], reverse = True)
        return sorted_nums[:k]