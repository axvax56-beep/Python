## 2-3 변수와 입력  직접 해보는 손코딩##

# 원의 둘레와 넓이 구하기
# 변수 선언과 할당
pi = 3.14159265
r = 10

# 변수 참조
print("원주율 =", pi)
print("반지름 =", r)
print("원의 둘레 =", 2*pi*r) #원의 둘레
print("원의 넓이 =", pi*r*r) #원의 넓이

# 입력 자료형 확인하기
# 입력을 받습니다
string = input("입력> ")

# #출력합니다
print("자료: ", string)
print("자료형: ", type(string))

# 입력받고 더하기
# 입력을 받습니다
string = input("입력> ")

# # 출력합니다
print("입력 +100: ", string + 100)

#int() 함수 활용하기
string_a = input("입력A> ")
int_a = int(string_a)

# string_b = input("입력B> ")
# int_b = int(string_b)

# print("문자열 자료: ", string_a + string_b)
# print("숫자형 자료: ", int_a + int_b)

# int()함수와 float() 함수 활용하기
# output_a = int("52")
# output_b = float("53.573")

# print(type(output_a), output_a)
# print(type(output_b), output_b)

# int()함수와 float()함수 조합하기
# input_a = float(input("첫 번쨰 숫자> "))
# input_b = float(input("두 번쨰 숫자> "))

# print("덧셈 결과: ", input_a + input_b)
# print("뺄셈 결과: ", input_a - input_b)
# print("곱셈 결과: ", input_a * input_b)
# print("나눗셈 결과: ", input_a / input_b)

# str()함수를 사용해 숫자를 문자열로 변환하기
# output_a = str(52)
# output_b = str(52.273)
# print(type(output_a), output_a)
# print(type(output_b), output_b)

# inch 단위를 cm 단위로 변경하기
# 숫자를 입력받습니다
# raw_input = input("inch 단위의 숫자를 입력해주세요: ")

# # # 입력받은 데이터를 숫자 자료형으로 변경하고 cm단위로 변경합니다
# inch = int(raw_input)
# cm = inch * 2.54

# # # 출력합니다
# print(inch, "inch는 cm 단위로", cm, "cm입니다.")

## 마무리 ##

# 확인문제4. 다음 코드는 inch 단위의 자료를 입력받아 cm 단위를 구하는 코드
# str_input = input('숫자 입력> ')
# num_input = int(str_input)

# print()
# print(num_input, "inch")
# print(num_input*2.54, "cm")

#확인문제5. 원의 반지름을 입력받아 원의 둘레와 넓이를 구하는 코드

# str_input = input("원의 반지름 입력> ")
# num_input = int(str_input)
# print()
# print("반지름: ", num_input)
# print("둘레: ", 2 * 3.14 * num_input)
# print("넓이: ", 3.14 * num_input **2)

#확인문제6. 두 변수 안에 있는 값을 교체하여 출력하는 코드

# a = input("문자열 입력> ")
# b = input("문자열 입력> ")
# print(a,b)

# c=a
# a=b
# b=c
 
# print(a,b)