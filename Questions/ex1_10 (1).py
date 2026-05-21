# 연산자 과제

# 문제 1.

# num1 = int(input("첫 번째 정수 입력: "))
# num2 = int(input("두 번쨰 정수 입력: "))

# print("몫은", num1//num2,"그리고 나머지는", num1%num2,"입니다.")
#----------------------------------------------------------------------------

# 문제 2.

# r = float(input("원의 반지름을 입력: "))
# print("원의 면적은", 3.14*r**2, "입니다.")
#----------------------------------------------------------------------------

# 문제 3.

# dollar = int(input("달러를 입력: "))
# won = dollar*1448.70
# print("한국 돈으로", won,"입니다." )
#----------------------------------------------------------------------------

# 문제 4.

# num1 = int(input("첫 번째 정수를 입력: "))
# num2 = int(input("두 번째 정수를 입력: "))
# num3 = int(input("세 번째 정수를 입력: "))

# print("세 수의 합은", num1+num2+num3, "입니다.")
# print("세 수의 평균은", (num1 +num2 +num3)/3, "입니다.")
#-----------------------------------------------------------------------------

# 문제 5.
# hour = int(input("시를 입력: "))
# minute = int(input("분을 입력: "))
# sec = int(input("초를 입력: "))

# print("00시 00분 00초를 기준으로", "{:02d} 시 {:02d} 분 {:02d} 초".format(hour, minute, sec),"가 흘렀습니다")
#-----------------------------------------------------------------------------------------------------------

# 문제 6.

# money = int(input("받은 돈: "))
# price = int(input("상품 가격: "))
# tex = int(price*(1/10))
# print("부가세: ", tex)
# print("잔돈: ", money -(tex +price))

#------------------------------------------------------------------------------------

# 문제 7.
# left_x = int(input("좌 상단의 x의 좌표:"))
# left_y = int(input("좌 상단의 y의 좌표:"))
# right_x = int(input("우 하단의 x의 좌표:"))
# right_y = int(input("우 하단의 y의 좌표:"))

# print("두 점이 이루는 직사각형의 넓이는", (right_x - left_x)*(right_y-left_y),"입니다.")

#-------------------------------------------------------------------------------------

# 문자열 연산자 과제

# 문제 1.

# s1 = input("s1= ")
# s2 = input("s2= ")

# print(s1 + s2)
# print(s2*3)

#--------------------------------------------------------------------------------------

# 문제 2.

# sentence = "I love Python programming"
# sentence.find("Python")
# print(sentence[7:13])

# 3. 문자열 다루기 (기능 함수) 과제

# 문제 1.

# message = input("message=")

# print("문자열의 길이: ", len(message))
# print("첫 번째 문자 : ", message[:1])
# print("마지막 문자: ", message[-1:])

# 문제 2.

# whitespace_string = "  PYTHON  "
# print(whitespace_string.lower())
# print(whitespace_string.strip())

# 문제 3.

# sentence = "Python is a great language"
# print("great" in sentence)

# 문제 4.

# phone_num1 = input("첫번째 자리 입력(3자리) : ")
# phone_num2 = input("두번째 자리 입력(4자리) : ")
# phone_num3 = input("세번째 자리 입력(4자리) : ")

# phone_num = "{}-{}-{}".format(phone_num1,phone_num2,phone_num3)

# print("입력된 전화번호는", "[", phone_num, "]", "입니다.")

# 문제 5.

mail_address = input("메일 주소 입력(@포함) :")