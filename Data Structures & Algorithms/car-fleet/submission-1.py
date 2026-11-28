class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pairs = list(zip(position, speed))
        
        pairs = sorted(pairs, key=lambda x: x[0], reverse=True)

        stack = []
        # append times, if collision, pop
        for p, s in pairs:
            time = (target - p) / s
            stack.append(time)

            if (
                len(stack) >= 2 and stack[-1] <= stack[-2]
            ):  # collision, pop faster coz now they're slower
                stack.pop()
        return len(stack)