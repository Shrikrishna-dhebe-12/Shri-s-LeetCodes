class Solution:
    def isNumber(self, s: str) -> bool:
        seen_digit = False
        seen_dot = False
        seen_exp = False
        digit_after_exp = True

        for i, ch in enumerate(s):
            if '0' <= ch <= '9':
                seen_digit = True
                digit_after_exp = True

            elif ch in ['+', '-']:
                if i > 0 and s[i - 1] not in ['e', 'E']:
                    return False

            elif ch == '.':
                if seen_dot or seen_exp:
                    return False
                seen_dot = True

            elif ch in ['e', 'E']:
                if seen_exp or not seen_digit:
                    return False
                seen_exp = True
                digit_after_exp = False

            else:
                return False

        return seen_digit and digit_after_exp