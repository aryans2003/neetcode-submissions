class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
 if (nums.size() < 2) return false;
        
        std::unordered_set<int> seen;
        for (int num : nums) {
            if (seen.find(num) != seen.end()) {
                return true; // Duplicate found
            }
            seen.insert(num);
        }
        return false; // No duplicates found
    }
};
