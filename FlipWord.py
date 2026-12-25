def flipword(s):
    if (len(s) == 1):
        return s[0]

    first_char = s[0]

    return flipword(s[1:]) + first_char

s = "Sam"
print(flipword(s)) 