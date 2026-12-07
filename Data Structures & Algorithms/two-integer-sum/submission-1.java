class Solution {
    public int[] twoSum(int[] nums, int target) {
        Map<Integer, Integer> map = new HashMap<>();
        for (int i = 0; i < nums.length; i++){
            map.put(nums[i], i);
        }
        for (int j = 0; j < nums.length; j++){
            int find = target - nums[j];
            if(map.get(find) != null && map.get(find) != j){
                int[] ans = {j, map.get(find)};
                return ans;
            }
        }
        int[] no = {};
        return no;
    }
}
