class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        
        ## implement DFS recusively first
        ## then use memoization

        if sum(nums) % 2 != 0 : return False
        else :
            target = sum(nums)/2

        memoization = [ [True] * len(nums) for i in range(sum(nums)//2) ]
        # print(memoization)

        def dfs(curr_sum, position) :

            nonlocal target
            nonlocal nums

            if position >= len(nums) : return False

            if curr_sum > target :
                return False
            elif curr_sum == target :
                return True
            else :
                if not memoization[curr_sum][position] : return False
                if dfs(curr_sum + nums[position], position + 1) : return True
                elif dfs(curr_sum, position + 1) : return True
                else : 
                    memoization[curr_sum][position] = False
                    return False

        return dfs(0, 0)
                