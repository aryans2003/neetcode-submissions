class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        int idx = 0;
        vector<int> answer;
        while(idx < nums.size())
        {
            for(int i = idx + 1; i < nums.size(); i++)
            {
                if(nums[i] + nums[idx] == target)
                {
                    answer.push_back(idx);
                    answer.push_back(i);
                    return answer;
                }
            }
            idx++;
        }
        return answer;
    }
};
