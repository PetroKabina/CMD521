x = float(input("Enter X:\n"))
z = float(input("Enter Z:\n"))

if(x+z <= 0):
	y = 5*x+2*z
elif(x+z > 0):
	y = 10*x-3*z
#else:
#	y = 'Not a valid number\n'

print('y = ', y)
