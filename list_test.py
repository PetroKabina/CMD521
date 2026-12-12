from numpy import unique

'''list = [1, "element", True] 
print(list[2])

list2 = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten']
print(len(list2))

print(list2[0]) 	# 0й елемент списку
print(list2[::5])	# друкувати всі з кроком 5
print(list2[:3])	# перші 3 елементи
print(list2[1:4])	# з 1го по 4й елемент
print(list2[0:7:3])	# з 0го по 7й з кроком 3
print(list2[9:2:-2])	# з 9й по 2й елемент з кроком 2 в зворотньому порядку
'''

raw_tags = "  python , JavaScript,  html , CSS, python, data-science, html  "
tags_list = []

# Очистити рядок від зайвих пробілів на початку і в кінці:
tags = raw_tags.strip()
# Розбити рядок на список окремих тегів (зважайте на коми).
tags = tags.split(",")

# Очистити кожен тег від пробілів навколо нього та привести всі теги до нижнього регістру (щоб "python " та "  python" стали однаковими "python").
# Підказка: тут допоможе цикл або генератор списку
for item in tags:
	item = item.lower().strip()
	tags_list.append(item)


# Видалити дублікати (залишити тільки унікальні теги).
tags_list = unique(tags_list)

# Відсортувати отриманий список за алфавітом.Вивести довжину фінального списку.
tags_list.sort()
print(len(tags_list))

# За допомогою зрізу вивести перші 3 теги з відсортованого списку.
print(tags_list[:3])
