import operator
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        res = []
        operations = {
            "+": operator.add,
            "-": operator.sub,
            "*": operator.mul,
            "/": lambda a, b: int(a / b),
        }

        for num in tokens:
            if num in "*+/-":
                num2 = res.pop()
                num1 = res.pop()
                # print(res)
                ans = operations[num](num1, num2)
                res.append(ans)
                # print(res)
            else:
                res.append(int(num))
                # print(res)

        return res[-1]
