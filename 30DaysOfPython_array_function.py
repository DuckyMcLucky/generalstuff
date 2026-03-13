# created for 30DaysOfPython by Asabeneh Yetayeh at https://github.com/Asabeneh/30-Days-Of-Python

global iterations
iterations = 0

global base
base = 1

def thing():
    global iterations
    global base
    exponent = -1
    if iterations < 5:
        for i in range(6):
            if exponent == -1:
                print(str(base), end=" ")
                exponent += 1
            elif i < 5:
                print(str(base**exponent), end=" ")
                exponent += 1
            else:
                base += 1
                iterations += 1
                print()
                thing()

thing()
