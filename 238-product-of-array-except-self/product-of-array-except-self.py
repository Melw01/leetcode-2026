class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)

        l_arr = [0] * n #[0,0,0,0]
        r_arr = [0] * n #[0,0,0,0]

        #l_arr[0] = 1  #[1,0,0,0]
        #r_arr[-1] = 1 #[0,0,0,1]

        l_current_product = 1
        r_current_product = 1

        for i in range(n):
            j = -i - 1
            l_arr[i] = l_current_product
            r_arr[j] = r_current_product

            l_current_product *= nums[i]
            r_current_product *= nums[j]
        
        return [l*r for l, r in zip(l_arr, r_arr)]