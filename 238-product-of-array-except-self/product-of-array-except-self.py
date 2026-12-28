class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        r_arr = [0] * n 
        l_arr = [0] * n
        r_arr[0] = 1
        l_arr[-1] = 1

        r_product = 1
        l_product = 1

        for i in range(n):
            j = -i - 1
            
            l_arr[i] = l_product
            r_arr[j] = r_product
            
            l_product *= nums[i]
            r_product *= nums[j]
        
        return [l*r for l, r in zip(r_arr, l_arr)]



       