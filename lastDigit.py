def lastDigit(number):
    return abs(number) % 10

if __name__ == "__main__":
    num = int(input("Enter a number: "))
    print("Output:", lastDigit(num))
