import re


def press(v, b):
    s = str(v)
    if b == "oct":
        return int(oct(v)[2:])
    if b == "bksp":
        return int(s[:-1]) if len(s) > 1 else 0
    if b.startswith("*"):
        return v * int(b[1:])
    if b.startswith("/"):
        return v // int(b[1:])
    if "->" in b:
        a, c = b.split("->")
        return int(s.replace(a, c))
    return int(b) if v == 0 else int(s + b)  # append digit(s)


def press_with_limit(v, b):
    res = press(v, b)
    if len(str(res)) > 4:
        return v
    return res


buttons = re.findall(r"\[([^\]]+)\]", open("input.txt").read())
seen = frontier = {0}
for _ in range(200):
    frontier = {press_with_limit(v, b) for v in frontier for b in buttons}
    seen |= frontier
print(sum(seen))
