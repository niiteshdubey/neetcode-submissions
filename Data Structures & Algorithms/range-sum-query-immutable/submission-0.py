class NumArray:

    def __init__(self, nums: List[int]):
        self.rangeSum = [0] * len(nums)
        self.rangeSum[0] = nums[0]
        for i in range(1, len(nums)):
            # print(self.rangeSum)
            # print(i, len(nums))
            self.rangeSum[i] = self.rangeSum[i - 1] + nums[i]


    def sumRange(self, left: int, right: int) -> int:
        return self.rangeSum[right] - (self.rangeSum[left - 1] if left > 0 else 0)


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)