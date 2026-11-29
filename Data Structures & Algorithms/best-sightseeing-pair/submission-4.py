class Solution:
    def maxScoreSightseeingPair(self, values: List[int]) -> int:

        # Replace inner loop, what does j need from i?
        # Score(i, j) = values[i] + i + values[j] - j
        # Running best left of values[i] + i

        bestLeft = values[0] + 0
        best = float("-inf")
        
        for j in range(1, len(values)):
            best = max(best, bestLeft + values[j] - j)
            bestLeft = max(bestLeft, values[j] + j) 
        return best

