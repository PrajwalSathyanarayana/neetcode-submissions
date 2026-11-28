class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums)-1 # 2 pointers 

        while l<=r: # check if the pointer is in bound
            mid = (l+r)//2 # find mid
            if nums[mid] == target: # if value at mid is equal to target, return mid (index)
                return mid
            elif nums[mid] < target: # if value at mid < target, move left pointer next to mid
                l = mid + 1
            else: # value at mid > target, move right pointer to mid - 1
                r = mid - 1
        return -1

#  0,1,2,3,4,5        
# -1,0,2,4,6,8 target = 10
# l = 0, r = 5
# 0<=5:yes; mid=5//2=2; 2<10:yes => l=3, r=5
# 3<=5:yes; mid=8//2=4; 6<10:yes => l=5, r=5
# 5<=5:yes; mid=10//2=5; 8<10:yes => l=6, r=5
# 6<=5: no => exit loop, return -1


#  0,1,2,3,4,5        
# -1,0,2,4,6,8 target = 8
# l = 0, r = 5
# 0<=5:yes; mid=5//2=2; 2<8:yes => l=3, r=5
# 3<=5:yes; mid=8//2=4; 6<8:yes => l=5, r=5
# 5<=5:yes; mid=10//2=5; 8==8:yes => return 5