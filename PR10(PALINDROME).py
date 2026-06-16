def is_palindrome(text):
    if len(text) <= 1:
        return True

    if text[0] != text[-1]:
        return False

    return is_palindrome(text[1:-1])


text = input("Введіть рядок: ")

if is_palindrome(text):
    print("Рядок є паліндромом.")
else:
    print("Рядок не є паліндромом.")