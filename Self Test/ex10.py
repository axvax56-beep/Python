# chapter 7-1. 표준 모듈

# p.407 random 모듈
import random
print("# random 모듈")

print("- rnadom():", random.random())

print("-uniform(10,20):", random.uniform(10,20))

print("-randrange(10):",random.randrange(10))

print("-choice([1,2,3,4,5]):", random.choice([1,2,3,4,5]))

print("-shuffle([1,2,3,4,5]):", random.shuffle([1,2,3,4,5]))

print("- sample([1,2,3,4,5], k=2):", random.sample([1,2,3,4,5], k=2))

#. p.410 os 모듈
import os

print("현재 운영체제:", os.name)
print("현재 폴더:", os.getcwd())
print("현재 폴더 내부의 요소:", os.listdir())

os.mkdir('hello')
os.rmdir('hello')

with open("original.txt", 'w') as file:
    file.write('hello')
os.rename("original.txt", "new.txt")

os.remove("new.txt")

os.system('dir')

#p .412 datetime 모듈
import datetime

print("# 현재 시각 출력하기")
now = datetime.datetime.now()
print(now.year, "년")
print(now.month, "월")
print(now.day, "일")
print(now.hour, "시")
print(now.minute, "분")
print(now.second, "초")
print()

print("# 시간을 포맷에 맞춰 출력하기")
output_a = now.strftime("%Y.%m.%d %H:%M:%S")
print(output_a)

# p.414 time 모듈

# import time

# print("지금부터 5초 동안 정지합니다!")
# time.sleep(5)
# print("프로그램을 종료합니다.")

#. p.415 urllib 모듈
from urllib import request

target = request.urlopen("http://google.com")
output = target.read()

print(output)

# 7-2 외부 모듈