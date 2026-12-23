entered_number = int(input('Enter number: '))
if entered_number > 7:
    print('Hello')

entered_name = input('Enter name: ')
if entered_name == 'John':
    print('Hello, John')
else:
    print('There is no such name')

elements = input('Enter elements separated by spaces: ')
for number in elements.split():
    num = int(number)
    if num % 3 == 0:
        print(num)
