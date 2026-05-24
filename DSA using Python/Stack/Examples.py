'''Content
1. Check for valid Parentheses
'''

#Check for valid Parentheses
#i/p = ({[()]}), o/p = Valid
s = "({[()]})"
stack = []
pairs = {
    ')': '(',
    '}': '{',
    ']': '['
}
valid = True
for ch in s:
    if ch in "({[":
        stack.append(ch)
    else:
        if not stack or stack[-1] != pairs[ch]:
            valid = False
            break
        stack.pop()

if valid and not stack:
    print("Valid")
else:
    print("Invalid")