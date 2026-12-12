numbers_list = []
found = False
found_list = []

while True:

	usr_input = int(input("Введіть число: "))

	if usr_input == 0:
		break

	numbers_list.append(usr_input)

print("\nСписок")
print("\nІндексований списк:")
for index in range(len(numbers_list)):
    print(f"Індекс [{index}] -> Елемент: {numbers_list[index]}")

search_query = int(input("\nШукати індекс за номером в списку: "))

for i in range (len(numbers_list)):
	found = numbers_list[i] == search_query
	if found:
		found_list.append(i)
		found = False

print(found_list)
