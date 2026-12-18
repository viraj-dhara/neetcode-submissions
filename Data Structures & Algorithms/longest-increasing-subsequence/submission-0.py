class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        
        dp_array = [1]

        for i, num in enumerate(nums) :

            if i == 0 : continue

            dp_array.append(1)
            j = i - 1

            while j >= 0 :

                if nums[j] < nums[i] : 
                    dp_array[i] = max(dp_array[i], dp_array[j] + 1)
                j -= 1
                
            
            # if j == -1 : 
            # else : 
            #     dp_array.append(dp_array[j] + 1)

        print(dp_array)
        return max(dp_array)