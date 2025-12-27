def firstUniqChar(s):
    d = {}

    for i in range(len(s)):
        if s[i] in d:
            d[s[i]] += 1
        else:
            d[s[i]] = 1

    for i in range(len(s)):
        if d[s[i]] == 1:
            return i

    return -1


s = input("Enter the string: ")
print(firstUniqChar(s))
