import math

numbers=[0,1,2,3,4,5]
exp_numbers=[]

for n in range (0, 5):
	exp_numbers.append(round(math.exp(numbers[n]), 2))

print(numbers, end='\t')
print('\n')
print(exp_numbers, end='\t')
print('\n')
