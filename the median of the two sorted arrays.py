class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):


        nums = nums1
        nums.extend(nums2)
        

        nums.sort()
        n = len(nums)

        if n%2 == 0:
            index1 = (n//2)-1
            index2 = n//2

            used = [nums[index1],nums[index2]]

            res = sum(used) / 2.0000
            return res
        else:
            index = ((n+1)//2)-1

            res = nums[index]

            return res