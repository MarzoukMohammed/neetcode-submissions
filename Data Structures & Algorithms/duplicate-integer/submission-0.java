class Solution {
    public boolean hasDuplicate(int[] nums) {
        Set<Integer> setNums = new HashSet<>();
        for(int i : nums){
            setNums.add(i);
        }
        if(setNums.size() ==  nums.length){
            return false;
        }
        return true;
    }
}