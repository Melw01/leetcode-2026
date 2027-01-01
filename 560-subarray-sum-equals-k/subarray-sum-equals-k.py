class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        running_sum = 0
        result = 0
        map = {0: 1}

        for num in nums:
            running_sum += num

            if running_sum - k in map:
                result += map[running_sum - k]
            
            map[running_sum] = map.get(running_sum,0) + 1
        return result