class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        n = len(nums)

        def backtrack(idx: int, path: List[int]) -> None:
            if idx == n:
                res.append(path[:])
                return

            path.append(nums[idx])
            backtrack(idx + 1, path)
            path.pop()

            backtrack(idx + 1, path)

        backtrack(0, [])
        return res