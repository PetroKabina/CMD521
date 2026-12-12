import re

input_text = str(input('Enter text to encrypt using Caesar cipher:\n\n'))
cipher = ''

for char in input_text:
	char = char.upper()
	code = ord(char)+1
	if code > ord('Z'):
		code = ord('A')
	cipher += chr(code)

print(f'Input text:\n{input_text}')
print(str(cipher))
