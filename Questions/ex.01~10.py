# 문제 1.

aaa = []
for n in range(1,6):
    int(input("정수를 입력하세요: "))
    aaa.append(n)
print(aaa)

print("- 입력된 정수 중에서 최대값: ", max(aaa))
print("- 입력된 정수 중에서 최소값: ", min(aaa))
print("- 입력된 정수 중에서 합: ", sum(aaa))