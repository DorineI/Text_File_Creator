name = input("Dorine \n")
color = input("yellow \n")

with open('example.txt', 'w') as file:
    file.write(f"{name} created this file\n")
    file.write(f"Favorite color: {color}")