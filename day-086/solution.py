"""Day 86 - Generate Parentheses (Backtracking).

Given n pairs of parentheses, return every combination of well-formed
parentheses. For n = 3 the answer is ["((()))", "(()())", "(())()",
"()(())", "()()()"].
"""


def generate_parentheses(n: int) -> list[str]:
    """Return all well-formed strings of n pairs of parentheses.

    Build the string one character at a time, tracking how many '('
    and ')' have been placed. An opening bracket can be added while
    fewer than n are used. A closing bracket can be added only while
    it would not outnumber the openings so far, which is exactly the
    condition for every prefix to stay valid. Those two rules prune
    every invalid string before it is ever built.
    """
    result: list[str] = []
    current: list[str] = []

    def backtrack(opened: int, closed: int) -> None:
        if len(current) == 2 * n:
            result.append("".join(current))
            return
        if opened < n:
            current.append("(")
            backtrack(opened + 1, closed)
            current.pop()
        if closed < opened:
            current.append(")")
            backtrack(opened, closed + 1)
            current.pop()

    backtrack(0, 0)
    return result


if __name__ == "__main__":
    assert generate_parentheses(0) == [""]
    assert generate_parentheses(1) == ["()"]
    assert generate_parentheses(2) == ["(())", "()()"]
    assert generate_parentheses(3) == [
        "((()))",
        "(()())",
        "(())()",
        "()(())",
        "()()()",
    ]
    # counts follow the Catalan numbers
    assert [len(generate_parentheses(k)) for k in range(6)] == [1, 1, 2, 5, 14, 42]
    print("all tests passed")
