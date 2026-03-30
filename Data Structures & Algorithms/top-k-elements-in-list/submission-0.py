class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        cnt = Counter(nums)

        Bucket = []
        for _ in range(n+1):
            Bucket.append([])

        for num, cnt in cnt.items():
            Bucket[cnt].append(num)

        result = []

        for j in range(n, 0 , -1):
            for num in Bucket[j]:
                result.append(num)
                if len(result) == k:
                    return result
            
        