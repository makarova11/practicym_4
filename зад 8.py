print('Здравствуйте! Как Вас зовут? ', end='')
name = input()
print(f'\nОчень приятно, {name}! Меня зовут Марк.')
print('\nСколько Вам лет? ', end='')
age = int(input())
mark_age = 2024 - 1944
if age < mark_age:
    print(f'\nДа, {name}, я старше Вас на {mark_age - age} лет.')
else:
    print(f'\nДа, {name}, Вы старше меня на {age - mark_age} лет.')
print('\nВам нравится программировать? ', end='')
answer = input().lower()
if answer == 'да':
    print('\nПревосходно! Уверен, у Вас получится написать множество полезных и хороших программ.')
else:
    print('\nЖаль. Я думал, Вы сможете написать интересную программу для меня.')
