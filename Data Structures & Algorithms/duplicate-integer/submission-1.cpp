#include <algorithm>
using namespace std;
class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        if(nums.size() < 2)
        {
            return false;
        }
        vector<int> sorted_nums;
        sorted_nums = nums;
        sort(sorted_nums.begin(), sorted_nums.end());
        for(int i = 0; i < sorted_nums.size(); i++)
        {
            if(sorted_nums[i] == sorted_nums[i+1])
            {
                return true;
            }
        }
        return false;
    }
};
