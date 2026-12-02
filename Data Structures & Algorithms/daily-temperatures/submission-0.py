class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        wait = [0 for _ in range(len(temperatures))]  # [0,0,0,0]

        idx_stack = []

        for i in range(len(temperatures)):
            while idx_stack and temperatures[i] > temperatures[idx_stack[-1]]:
                popped = idx_stack.pop()
                wait[popped] = i - popped

            idx_stack.append(i)

        return wait
