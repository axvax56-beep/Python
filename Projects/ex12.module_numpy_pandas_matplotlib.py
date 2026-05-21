# 데이터를 수집했다면 분석
# 데이터 분석을 쉽게 해주는 대표적인 외부 모듈: numpy, pandas
# 보기 편하게 시각화(그래프)해주는 외부 모듈: matplotlib

# 외부 모듈 설치
# pip install numpy
# pip install pandas
# pip install matplotlib

# 1. numpy (numberic python): 배열같은 대량의 데이터를 행렬 수학계산 해주는 기능모듈

# 1-1. 일반적인 파이썬의 배열(리스트)
aaa = [10,20,30]
bbb = [4,5,6]

# 파이썬의 배열(리스트)는 덧셈을 하면 산수덧셈이 아니라 concat()이 되어 요소가 추가됨
ccc = aaa+bbb
print(ccc)

# 1-2. numpy 배열로 만들어서 산술덧셈을 수행
import numpy as np

aa = np.array([10,20,30]) # 리스트를 numpy용 배열자료형으로 만들기
bb = np.array([4,5,6])

# 배열끼리 산술 덧셈
cc = aa + bb
print(cc)

# 사칙연산 모두 가능
print(aa-bb)
print(aa*bb)
print(aa/bb)

# 사칙연산말고도 많은 기능 있음
print()
#---------------------------------------------------------------------------------------

# 2. pandas: 엑셀이나, csv처럼 표형태의 데이터를 실제 표처럼 쉽게 다룰 수 있도록 해주는 모듈 (매우 많이 사용)
import pandas as pd

# csv 파일을 읽어와서 행열 표형태(DataFrame이라고 부름)로 만들어줌
aa = pd.read_csv('Projects/files/scores.csv')
print(aa)