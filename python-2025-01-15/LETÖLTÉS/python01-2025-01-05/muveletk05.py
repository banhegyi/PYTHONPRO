# num = int(input('Adj meg egy számot: '))


# if num > 10:
#     print('Nagyobb')
# elif num < 10:
#     print('Kisebb')
# else:
#     print('Egyenlő')

# name = input('Adj meg egy nevet: ')

# email = input('Adj meg egy email címet: ')

password = input('Adj meg egy jelszót legyen benne specialis karakter és 8 hosszúságú legyen: ')
# profession = input('Adj meg a foglalkozásod nevet: ')

# print(f'A neve: {name}')
# print(f'A foglalkozásod: {profession}')
# print(f'Az email cím: {email}')

if password.isalnum():
    print('A jelszó legalább egy betűvel vagy számmal kell állnia')
else:
    if len(password) < 8:
        print("Nem megfelelő a jelszó hossza")
    else:
        print('Megfelelő')