import java.util.Arrays;

public class MaximumSumCircularSubarray {
    public static void main(String[] args) {
        int ans = maxSubarraySumCircular(new int[]{1, -2, 3, -2});
        System.out.println(ans);
    }

    public static int maxSubarraySumCircular(int[] nums) {
        int big = nums[0];
        int small = nums[0];
        int cur_big = nums[0];
        int cur_small = nums[0];
        for (int i = 1; i < nums.length; i++) {
            cur_big = Math.max(nums[i], cur_big+nums[i]);
            big = Math.max(big, cur_big);
            cur_small = Math.min(nums[i], cur_small + nums[i]);
            small = Math.min(cur_small, small);

        }
        int sum = Arrays.stream(nums).sum();
        if (sum == small) {
            return big;
        }
        return Math.max(big, sum - small);

    }
}
