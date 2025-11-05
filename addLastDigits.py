def addLastDigits(input1, input2):
    last1 = abs(input1) % 10
    last2 = abs(input2) % 10
    return last1 + last2

if __name__ == "__main__":
    n1 = int(input("Enter first number: "))
    n2 = int(input("Enter second number: "))
    print("Output:", addLastDigits(n1, n2))
