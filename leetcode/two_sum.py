# 給整數陣列 nums 和 target，回傳加總等於 target 的兩個數的索引；保證剛好一組答案，同一個元素不能用兩次。

def two_sum(nums: list[int], target: int) -> list[int]:
    num_to_index:dict[int, int] = {}
    for index, num in enumerate(nums):
        complement = target - num
        if complement in num_to_index:
            return [num_to_index[complement], index]
        num_to_index[num] = index
    raise ValueError("no two numbers add up to target")
