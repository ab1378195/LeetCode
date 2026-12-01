from typing import List
from math import inf
from collections import defaultdict


class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        # 记录各个factor的频次
        cnt_factor = [0] * (n + 1)
        min_price = inf
        for factor, price in items:
            cnt_factor[factor] += 1
            min_price = min(min_price, price)

        # 记录各个factor可以被多少个商品对应的factor整除
        cnt_multi = [0] * (n + 1)
        # 特定price的商品有几次获得赠品的机会(不同商品可能price相同,此处合并)
        sum_cnt = defaultdict(int)
        for factor, price in items:
            # 价格高于2*min_price的不考虑购买,不如直接买2个min_price的
            if price >= min_price * 2:
                continue
            if cnt_multi[factor] == 0:
                for j in range(factor, n + 1, factor):
                    cnt_multi[factor] += cnt_factor[j]
            # 赠品不包括自身
            cnt = cnt_multi[factor] - 1
            if cnt > 0:
                sum_cnt[price] += cnt

        ans = 0
        for price in sorted(sum_cnt):
            if budget < price:
                break
            # 价格小于2*min_price的,如果预算允许,买cnt次,获得最多的赠品
            c = min(sum_cnt[price], budget // price)
            budget -= price * c
            ans += c * 2
        # 剩余的钱买最便宜的商品
        return ans + budget // min_price


if __name__ == "__main__":
    solution = Solution()
    print(solution.maximumSaleItems([[1, 6], [2, 4], [3, 5]], 19))
    print(
        solution.maximumSaleItems(
            [[2, 8], [1, 10], [6, 6], [4, 12], [5, 20], [5, 17]], 35
        )
    )
