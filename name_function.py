from mainc import get_formated_name
print("Enter 'q' any time to quit")
while True:
    first = input("First name: ")
    if first == 'q':
        break
    last = input("Last name: ")
    if last == 'q':
        break
    formatted_name = get_formated_name(first, last)
    print(f"Hello, {formatted_name}!")
