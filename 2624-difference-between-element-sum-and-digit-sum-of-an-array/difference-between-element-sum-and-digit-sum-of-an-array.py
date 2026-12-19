class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        element_sum = 0
        digit_sum = 0

        for num in nums:
            element_sum += num
            temp = num
            while temp > 0:
                digit_sum += temp % 10
                temp //= 10

        return abs(element_sum - digit_sum)