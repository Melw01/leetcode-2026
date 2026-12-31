class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()

        n = len(nums)
        ans = []

        for i in range(n):
            if nums[i] > 0: 
                break # The sum will never be 0 if the lowest number is a positive number

            if i > 0 and nums[i] == nums[i-1]:
                continue # If we encounter the same number, skip it. Edge case is the 0th item
            
            low = i + 1
            high = n - 1

            while low < high:
                sum = nums[i] + nums[low] + nums[high]

                if sum == 0:
                    ans.append([nums[i], nums[low], nums[high]])
                    low += 1
                    high -= 1

                    #check if the next low / next high is the same number. Stop until it's not

                    while low < high and nums[low] == nums[low - 1]:
                        low += 1 
                    while low < high and nums[high] == nums[high + 1]:
                        high -= 1
                elif sum < 0:
                    low += 1
                else:
                    high -= 1
        return ans