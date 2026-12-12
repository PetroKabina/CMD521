customerList = ["James", "Joe", "Alice", "Roger", "James", "John", "Alice", "Alice"]

myCustomer="Alice"

def checkCustomer(a1, customerList):
	result = 0;
	print('ClientId: ')
	for i in range(len(customerList)):
		if customerList[i] == a1:
			print(i)
			result += 1;
	return result

if checkCustomer(myCustomer, customerList)>1:
	print(f"Client {myCustomer} has discount!")


