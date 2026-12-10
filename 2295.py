class Solution:
    """逆向思维,倒着看operations就能直接看到每个数执行后最终的变化效果"""

    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        mp = {}
        for x, y in reversed(operations):
            # 因为是倒序,所以当mp[y]已经存在时,代表会有多次操作,mp[y]已经记录了最终变化的结果
            # 如果mp[y]尚未存在,那么此次operation即为该x的最后一次操作,变为y即可
            mp[x] = mp.get(y, y)
        # 依照记录的映射关系变化nums,如果没有记录的映射关系说明不用变化,输出原数字即可
        return [mp.get(x, x) for x in nums]


if __name__ == "__main__":
    solution = Solution()
    print(solution.arrayChange([1, 2, 4, 6], [[1, 3], [4, 7], [6, 1]]))
    print(solution.arrayChange([1, 2], [[1, 3], [2, 1], [3, 2]]))
    print(solution.arrayChange([1], [[1, 2], [2, 3], [3, 1000000], [1000000, 1]]))
