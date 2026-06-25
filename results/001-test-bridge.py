def sum_of_evens(numbers):
    """
    计算列表中所有偶数的和。

    参数:
        numbers (list): 包含整数的列表

    返回:
        int: 所有偶数元素的和
    """
    # 使用列表推导式筛选偶数，然后求和
    return sum(num for num in numbers if num % 2 == 0)


# ----- 测试用例 -----
if __name__ == "__main__":
    # 测试用例 1：混合正数
    nums1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    result1 = sum_of_evens(nums1)
    print(f"输入: {nums1} -> 偶数之和: {result1}")  # 期望 30

    # 测试用例 2：包含负数
    nums2 = [-4, -3, -2, -1, 0, 1, 2, 3, 4]
    result2 = sum_of_evens(nums2)
    print(f"输入: {nums2} -> 偶数之和: {result2}")  # 期望 -4 + -2 + 0 + 2 + 4 = 0

    # 测试用例 3：全部奇数
    nums3 = [1, 3, 5, 7, 9]
    result3 = sum_of_evens(nums3)
    print(f"输入: {nums3} -> 偶数之和: {result3}")  # 期望 0

    # 测试用例 4：空列表
    nums4 = []
    result4 = sum_of_evens(nums4)
    print(f"输入: {nums4} -> 偶数之和: {result4}")  # 期望 0
