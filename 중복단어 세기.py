string = input("문자열을 입력하시오:")
words = string.split()
count = {}
for word in words:
    word = word.lower()  
    if word not in count:
        count[word] = 1
    else:
        count[word] += 1  

for word, count in count.items():
    print(f"{word}:{count}번")
