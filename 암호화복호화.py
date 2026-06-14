def encrypt(text, shift):
    encrypted = ""
    for char in text:
        if char.isalpha():
            charcode = ord(char)
            if char.islower():
                encryptedcode = ((charcode - ord('a') + shift) % 26) + ord('a')
            else:
                encryptedcode = ((charcode - ord('A') + shift) % 26) + ord('A')
            encryptedchar = chr(encryptedcode)
            encrypted += encryptedchar
        else:
            encrypted += char
    return encrypted

input_text = input("암호화할 문자열을 입력하세요: ")
shift_number = int(input("암호화에 사용할 시프트 값을 입력하세요 (양수 또는 음수):"))
encrypted_text = encrypt(input_text, shift_number)
print("암호화된 문자열:", encrypted_text)
