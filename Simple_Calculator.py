def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    return a/b

def mod(a,b):
    return a%b

def pow(a,b):
    return a**b

def Tdiv(a,b):
    return a//b


running = True
count = 1
ANS = []

while running:

    if count == 1:
        a = float(input("Number: "))
    else:
        a=c
        print("Number: ",c)
    op = input("Operation: ")
    b = float(input("Number: "))

    match op:
        case "+":
            c = add(a,b)
            print(c)
        case "-":
            c = sub(a,b)
            print(c)
        case "*":
            c = mul(a,b)
            print(c)
        case "/":
            c = div(a,b)
            print(c)
        case "%":
            c = mod(a,b)
            print(c)
        case "**":
            c = pow(a,b)
            print(c)
        case "//":
            c = Tdiv(a,b)
            print(c)
        case _:
            print("Invalid operation. Quiting.")
            running = False
            break

    q = input("Press s to SAVE value or c to CONTINUE with this value or q to QUIT: ")

    if q == "s":
        ANS.append(c)
        count = 1
        print("Here are the saves:")
        n = 1
        for i in ANS:
            print(n,". ",i)
    elif q == "c":
        count+=1
    elif q == "q":
        running = False
        break
    else:
        print("Invalid option. Quiting")
        running = False
        break