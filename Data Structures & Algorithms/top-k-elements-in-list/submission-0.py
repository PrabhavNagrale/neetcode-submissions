class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        bucket1 = {}

        for num in nums:
            bucket1[num] = bucket1.get(num, 0)+1 
        top_k = sorted(bucket1, key =bucket1.get, reverse=True)[:k]
        return top_k


print(Solution().topKFrequent([1,2,3,1,1], k = 2))