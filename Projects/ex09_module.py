# 모듈: 하나의 python 파일에 모든 코드를 작성하면 기능별로 관리하거나 재사용하기 어려움
# 모듈은 여러변수와 함수를 가지고 있는 코드 파일의 집합체

# 모듈의 종류
# 1. 표준모듈: 파이썬에 기본으로 내장되어 있어서 별도의 다운로드 설치 필요없이 import만 하면 사용가능 (표준함수는 아님)
# 2. 외부모듈: 파이썬 설치할때 같이 설치된 pip(CLI 패키지 인스톨러 프로그램 - Package Installer for Python)으로 다운로드 설치 후 import하여 사용

# 먼저 표준모듈 중 활용이 많은 모듈들

# 1. math 모듈: 수학적 연산기능(funtion함수)들을 모아놓은 모듈 ~머신러닝에서 많이 활용

import math # 모듈 적용

print(math.sin(1))
print(math.cos(1))
print(math.log(100,10)) # 10의 몇승을 해야 100일까?
print(math.log(8,2))
print(math.floor(3.7)) # 소수점 내리기 3
print(math.ceil(3.2)) # 소수점 올리기(반올림이 아니라 무조건 올리기) 4
print()

# 반올림은 표준함수 round()를 이용
print(round(3.7))
print(round(3.2))
print()

# 함수가 아닌 값을 가진 변수도 모듈안에 존재함
print(math.pi)
print()

# 1-1. 모듈의 기능을 사용할 때마다 math 라는 모듈명을 쓰고 함수명을 쓰기에 번거로움
# 만약 모듈명이 길다면 비효율적
# 그래서 import 하면서 module명을 다르게 바꿔 부를 수 있음

import math as m
print(m.pow(3,2)) # 3의 2제곱
print()

# 1-2 모듈 안에 있는 기능 중에서 매우 자주 사용하는 기능이 있다면 모듈명을 쓰는거조차 번거로움
# import할 때 표준함수처럼 함수명만 쓰면 되도록 모듈 전체가 아닌 함수만 import할 수 있음

from math import floor, ceil # 한 개 이상 뽑아올 수 있음
print(floor(3.7))
print()
#------------------------------------------------------------------------------------------

# 2. random 모듈: 랜덤한 값을 제공하는 기능을 가진 모듈
import random

print(random.random()) # 0.0 ~ 0.999999999999999 사이의 랜덤한 정수값 제공
print(random.randrange(5,16)) # 5 ~ 15 사이의 랜덤한 정수값 제공
print()

# 리스트의 요소 중 랜덤하게 값을 선택
aaa = [10,20,30,40,50]
print(random.choice(aaa)) # 리스트 aaa의 요소중 1개 선택
print(random.sample(aaa,3)) # 리스트 aaa의 요소중 랜덤한 3개 선택(리스트로 결과를 줌)
print()

# 예) 로또 번호 추천
lotto = list(range(1,46))

# 로또 번호 45개중 6개를 랜덤하게 선택
nums = random.sample(lotto, 6)
print(nums)

#낮은 번호 순으로 정렬
nums.sort()
print(nums)
print("="*20)
print()

# 3. os 모듈: 운영체제와 관련된 기능 모듈
import os

print("현재 작업폴더: ",os.getcwd()) # current working directory
print('현재 폴더목록: ',os.listdir()) # 현재폴더의 파일 및 폴더 목록

# 폴더 만들기
#s.mkdir('image')
# 존재하는 폴더명을 다시 만들려고 하면 에러! 그래서 존재하지 않을때만 만들도록
if not os.path.isdir('image'):
    os.mkdir('image')

# 폴더 삭제하기
if os.path.isdir('image'):
    os.rmdir('image')

# 파일명 변경해보기
if os.path.exists('aaa.txt'):
    os.rename('aaa.txt', 'new name.txt')

# 폴더 위치 이동
print("현재 폴더 위치: ", os.getcwd())
os.chdir('..') #상위폴더로
print("현재 폴더 위치: ", os.getcwd())
os.chdir('Python')
print("현재 폴더 위치: ", os.getcwd())

# cmd나 터미널 창에서 작성했던 대부분의 명령어를 파이썬 코드로 실행시킬 수 있음
os.system('dir') # 터미널에 dir 명령어를 쓰는 것과 같은 기능

# 함수를 사용하는 취소선같은 것이 보인다면 더이상 사용을 권장하지않는다는 표현 (deprecated되었다)
import subprocess
subprocess.run('dir', shell=True)
os.chdir('Projects')
subprocess.run('python ex02_variable.py', shell=True)
print("-"*30)
print()
#------------------------------------------------------------------------------------------

# 4. datetime: 날짜 및 시간과 관련된 기능 모듈
import datetime

# 현재 날짜와 시간을 얻어오는 기능
now = datetime.datetime.now()
print(now)
print(now.year)
print(now.month)
print(now.day)
print(now.hour)
print(now.minute)
print(now.second)

# 특정 시간 변경 기능
future = now.replace(year=(now.year+1)) # 원본은 그대로
print(future)
print(now)
print()

# 경과시간 같은 것을 계산해야 하는 경우가 있음
# 경과시간을 계산하기 편하게 시간의 기록을 카운팅하는 값이 존재함
print(now.timestamp()) # 1970-01-01 0:0:0 초부터 밀리세컨드마다 카운팅된 값
print()

# 타임스탬프로 기록값 숫자를 통해 특정 작업이 얼마나 소요되었는지 확인 가능

start = datetime.datetime.now() # 이 순간의 시간

# 특정작업!!
# for n in range(10000):
#     print(n, end='  ')

end = datetime.datetime.now() # 이 순간의 시간

# 경과시간 = 종료시간 - 시작시간
elipsed_time = end - start
print(elipsed_time)
print()

# 날짜 계산 프로그램 만들기
a_day = datetime.datetime(2026,4,29) # 특정 날짜 만들기
today = datetime.datetime.now()

print ('개강일로부터', today - a_day,"일 지났습니다.") # 날짜와 시간까지 출력
print ('개강일로부터', (today - a_day).days, "일 지났습니다.") # 날짜만 출력
print("-"*30)
print()

# 5. time 모듈
import time

print('3초간 프로그램을 정지하겠습니다. 잠시만 기다려주세요.')
time.sleep(3)
print("프로그램이 다시 시작됩니다.")

# 타임스탬프로 더 간단하게
print(time.time())
print(time.time_ns()) # nano second 단위

# 6. urllib 모듈: URL 관련 기능 모듈
from urllib import request

url = request.urlopen('http://www.naver.com')
data = url.read()
print(data)

