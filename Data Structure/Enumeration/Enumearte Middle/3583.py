from typing import List
from collections import defaultdict


class Solution:
    def specialTriplets(self, nums: List[int]) -> int:
        has_i = defaultdict(int)
        has_k = defaultdict(int)
        ans = 0
        for num in nums[1:]:
            has_k[num] += 1
        for j, num in enumerate(nums[1:], 1):
            has_i[nums[j - 1]] += 1
            has_k[nums[j]] -= 1
            ans += has_i[num * 2] * has_k[num * 2]
        return ans % 1_000_000_007


if __name__ == "__main__":
    solution = Solution()
    print(solution.specialTriplets([6, 3, 6]))
    print(solution.specialTriplets([0, 1, 0, 0]))
    print(solution.specialTriplets([8, 4, 2, 8, 4]))
    print(solution.specialTriplets([84, 2, 93, 1, 2, 2, 26]))
