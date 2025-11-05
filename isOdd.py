def isOdd(number):
    if number % 2 != 0:
        return 2
    else:
        return 1

if __name__ == "__main__":
    num = int(input("Enter a number: "))
    print("Output:", isOdd(num))
