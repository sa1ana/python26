def program(str1, str2):
    pairs1 = {}
    pairs2 = {}

    for i in range(len(str1) - 1):
        pairs1[str1[i] + str1[i + 1]] = True

    for i in range(len(str2) - 1):
        pairs2[str2[i] + str2[i + 1]] = True

    count = 0
    for pair in pairs1:
        if pair in pairs2:
            count += 1
    return count

if __name__ == "__main__":
    result = program("xadasw", "xad")
    print("Совпадений: ", result)