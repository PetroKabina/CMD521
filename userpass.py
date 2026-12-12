users=[
	['user1', '111'],
	['user2', '2222'],
	['user3', '33333']
      ]

def printInfo(*clients):
	for i in range(len(clients)):
		if i == 0:
			print("Login: {}".format(clients[i]))
		elif i == 1:
			print("Password: {}".format(clients[i]))

for user in users:
	printInfo(*user)
