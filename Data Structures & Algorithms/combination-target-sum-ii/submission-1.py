class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()

        def backtrack(start, cur, total):
            if total == target:
                res.append(cur[:])
                return

            for i in range(start, len(candidates)):
                # Skip duplicates at the same recursion level
                if i > start and candidates[i] == candidates[i - 1]:
                    continue

                # Since candidates are sorted, no need to continue
                if total + candidates[i] > target:
                    break

                cur.append(candidates[i])
                backtrack(i + 1, cur, total + candidates[i])
                cur.pop()

        backtrack(0, [], 0)
        return res