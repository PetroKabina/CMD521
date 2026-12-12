var1 = input("Enter number: ")
var2 = input("Enter number: ")
var3 = input("Enter number: ")
var4 = input("Enter number: ")
var5 = input("Enter number: ")
var6 = input("Enter number: ")
var7 = input("Enter number: ")

number = [var1,var2,var3,var4,var5,var6,var7]

print(number)
print(number[0])
number[1]=111
print(number)
number[3] = number[1]
print(number)
print(f"Length list={len(number)}")
del number[3]
print(number)
print(f"Length list={len(number)}")
del number[-2]
print(number)
print(f"Length list={len(number)}")

var8 = int(input("Append number: "))
var9 = int(input("Append number: "))

number.append(var8)
print(number)
print(f"Length list={len(number)}")
number.insert(0,var9)
print(number)
print(f"Length list={len(number)}")
