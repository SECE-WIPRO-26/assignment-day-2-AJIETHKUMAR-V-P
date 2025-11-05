def secondLastDigit(number):
    number = abs(number)
    if number < 10:
        return -1
    else:
        return (number // 10) % 10

if __name__ == "__main__":
    num = int(input("Enter a number: "))
    print("Output:", secondLastDigit(num))
