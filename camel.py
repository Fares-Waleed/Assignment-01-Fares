n = input("camelCase: ")
snake_case = ""

for character in n:
    if character.isupper():
        snake_case += "_" + character.lower()
    else:
        snake_case += character

print(snake_case)
