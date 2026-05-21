# 직접 쓰는 손코딩 p.134~

# format() 함수로 숫자를 문자열로 변환하기
# string_a = "{}".format(10)

# # 출력하기
# print(string_a)
# print(type(string_a))

# format() 함수의 다양한 형태

# formet() 함수로 숫자를 문자열로 변환하기
# format_a = "{}만 원".format(5000)
# format_b = "파이썬 열공하여 첫 연봉 {}만 원 만들기".format(5000)
# format_c = "{} {} {}".format(3000, 4000, 5000)
# format_d = "{} {} {}".format(1, "문자열", True)

# print(format_a)
# print(format_b)
# print(format_c)
# print(format_d)

# 정수를 특정 칸에 출력하기

# 정수
# output_a = "{:d}".format(52)
# # 특정 칸에 출력하기
# output_b = "{:5d}".format(52) # 5칸
# output_c = "{:10d}".format(52) # 10칸
# #빈칸을 0으로 채우기
# output_d = "{:05d}".format(52) #양수
# output_e = "{:05d}".format(-52) #음수

# print("#기본")
# print(output_a)
# print("#특정 칸에 출력하기")
# print(output_b)
# print(output_c)
# print("#빈칸을 0으로 채우기")
# print(output_d)
# print(output_e)

#기호 붙여 출력하기
#기호와 함꼐 출력하기
# output_f = "{:+d}".format(52) #양수
# output_g = "{:-d}".format(-52) #음수
# output_h = "{: d}".format(52) #양수: 기호 부분 공백
# output_i = "{: d}".format(-52) #음수: 기호 부분 공백

# print("# 기호와 함께 출력하기")
# print(output_f)
# print(output_g)
# print(output_h)
# print(output_i)

# 조합해보기
# output_h = "{:+5d}".format(52) # 기호를 뒤로 밀기: 양수
# output_i = "{:+5d}".format(-52) # 기호를 뒤로 밀기: 음수
# output_j = "{:=+5d}".format(52) # 기호를 앞으로 밀기: 양수
# output_k = "{:=+5d}".format(-52) # 기호를 앞으로 밀기: 음수
# output_l = "{:+05d}".format(52) # 0으로 채우기: 양수
# output_m = "{:+05d}".format(-52) # 0으로 채우기: 음수

# print(output_h)
# print(output_i)
# print(output_j)
# print(output_k)
# print(output_l)
# print(output_m)

#다양한 형태의 부동 소수점 출력하기
# output_a = "{:f}".format(52.273)
# output_b = "{:15f}".format(52.273)
# output_c = "{:+15f}".format(52.273)
# output_d = "{:+015f}".format(52.273)

# print(output_a)
# print(output_b)
# print(output_c)
# print(output_d)

#마무리 문제

# 3.

# a = int((input("> 1번쨰 숫자: ")))
# b = int((input("> 2번째 숫자: ")))

# print()
# print("{} + {} = {}".format(a,b,a+b))

# 4.

# string = "hello"

# string.upper()
# print('A 지점: ', string)

# print("B 지점: ", string.upper())

# # 도전과제 1. 구의 부피와 겉넓이
# pi = 3.141592
# r = int(input("구의 반지름을 입력해주세요: "))
# print("= 구의 부피는", 4/3*pi*r**3,"입니다.")
# print("= 구의 겉넓이는", 4*pi*r**2, "입니다.")

# 도전과제 2. 피타고라스 정리

# a = float(input("밑변의 길이를 입력해주세요: "))
# b = float(input("높이의 길이를 입력해주세요: "))
# c = (a**2 + b**2)**(1/2)
# print("빗변의 길이는",c,"입니다.")