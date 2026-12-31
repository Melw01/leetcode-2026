class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()

        n = len(nums)
        ans = []

        for i in range(n):
            if nums[i] > 0:
                break
            
            if i > 0 and nums[i] == nums[i-1]:
                continue
            
            low = i + 1
            high = n - 1

            while low < high: 
                sum = nums[i] + nums[low] + nums[high]

                if sum == 0:
                    ans.append([nums[i], nums[low], nums[high]])
                    low += 1
                    high -= 1

                    while low < high and nums[low] == nums[low - 1]:
                        low += 1
                    while low < high and nums[high] == nums[high + 1]:
                        high -= 1
                
                elif sum > 0: 
                    high -= 1
                else: 
                    low += 1
            
        return ans




        