# 직접 해보는 손코딩 (함수2)

# p. 327 파일 열고 닫기

# with open("basic.txt", 'w') as file:
file = open('basic.txt', 'w') # 파일 열기
file.write("hello python programming") # 파일에 텍스트 쓰기
file.close() # 파일 닫기


# p.330 read() 함수로 텍스트 읽기
with open("basic.txt", 'r') as file:
    contents = file.read()
print(contents)

# p.331 랜덤하게 1000명의 키와 몸무게 만들기
import random

hanguls = list("가나다라마바사아자차카타파하")

with open("info.txt", 'w') as file:
    for i in range(1000):
        name = random.choice(hanguls) + random.choice(hanguls) 
        weight = random.randrange(40,100)
        height = random.randrange(140,200)

        file.write("{},{},{}\n".format(name, weight, height))