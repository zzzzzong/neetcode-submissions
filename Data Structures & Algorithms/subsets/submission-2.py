class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        self.ans = []
        n = len(nums)

        self.backtrack(nums, [], 0, n)

        return self.ans

    def backtrack(self, nums: list[int], arr: list[int], idx: int, n: int) -> None:
        if idx == n:
            self.ans.append(arr[:])
            return

        arr.append(nums[idx])
        self.backtrack(nums, arr, idx + 1, n)

        arr.pop()
        self.backtrack(nums, arr, idx + 1, n)