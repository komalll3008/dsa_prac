# Q2. Write a Python program using stack to check
# whether the given expression has balanced parentheses.

def check_balance(expression):
    stack = []

    for ch in expression:

        if ch in "({[":
            stack.append(ch)

        elif ch in ")}]":

            if len(stack) == 0:
                return False

            top = stack.pop()

            if (ch == ')' and top != '(') or \
               (ch == '}' and top != '{') or \
               (ch == ']' and top != '['):
                return False

    return len(stack) == 0


exp1 = "{[()]}"
exp2 = "{[(])}"

if check_balance(exp1):
    print(exp1, "Balanced")
else:
    print(exp1, "Not Balanced")

if check_balance(exp2):
    print(exp2, "Balanced")
else:
    print(exp2, "Not Balanced")