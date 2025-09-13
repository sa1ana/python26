def filterr(numbers, x):
    for number in numbers:
        if number > x:
            yield number

def printt(numbers, x):
    generator = filterr(numbers, x)

    print("Элементы, большие ", x, " : ")
    for element in generator:
        print(element)

if __name__ == "__main__":
    numbers_list = [5, 2, 8, 1, 9, 3, 7]
    Z = 4

    printt(numbers_list, Z)