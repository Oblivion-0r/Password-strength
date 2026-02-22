user = input()
length = len(user)
nums = False
nums = any(num.isdigit() for num in user)
upper_letters = False
upper_letters = any(char.isupper() for char in user)
special_char = False
for schar in user:
    if not schar.isalpha() and not schar.isdigit():
        special_char = True
if len(user) >= 8 and nums and upper_letters and special_char:
    print('Strong') 
elif len(user) >= 6 and nums:
    print('Medium')
elif len(user) <= 6:
    print('Weak')