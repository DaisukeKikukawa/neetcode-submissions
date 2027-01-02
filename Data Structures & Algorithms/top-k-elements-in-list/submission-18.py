class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        output = []

        for num in nums:
            count[num] = count.get(num,0) + 1
        
        sorted_count = sorted(count.items(), key=lambda x:x[1], reverse=True)

        for i, (key,_) in enumerate(sorted_count,1):
            output.append(key)
            if i == k:
                break
        
        return output