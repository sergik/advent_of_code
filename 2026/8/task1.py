# Seed: ndsmjrhf
# Password start: 1489
# Password length: 16


def main():
    seed = "ndsmjrhf"
    start = 1489
    p_len = 16

    print(get_pwd("abcde", 60 + 100000000000000, 8))
    print(get_pwd(seed, start, p_len))


def get_pwd(seed, start, p_len):
    pwd = seed
    i = 0
    l = 1
    while start + p_len > len(pwd):
        print(len(pwd))
        postfix = pwd[i : i + l]
        pwd += postfix[::-1]

        i = i + 1
        l += 1
    return pwd[start - 1 : start - 1 + p_len]


main()
