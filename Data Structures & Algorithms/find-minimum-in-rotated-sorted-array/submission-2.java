class Solution {
    public int findMin(int[] nums) {
        int l = 0;
        int r = nums.length - 1;
        int mid=0;

        if (nums[l] < nums[r]) {
            return nums[l];
        }

        while(l<=r) {
            mid = (l+r) / 2;
            if (nums[l]<nums[mid]) {
                l = mid;
            } else if (nums[r] > nums[mid]) {
                r = mid;
            } else {
                return nums[r];
            }
        }
        return 0;
    }
}
