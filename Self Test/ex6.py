# 직접 해보는 손코딩 (함수)

# P. 275 기본적인 함수

def print_3_times():
    print("안녕하세요")
    print("안녕하세요")
    print("안녕하세요")

print_3_times()
print()

#--------------------------------------------------

# P.276 매개변수의 기본

def print_n_times(value, n):
    for i in range(n):
        print(value)

print_n_times('안녕하세요', 5)
print()

#---------------------------------------------------

# P.278 가변 매개변수 함수

def print_n_times(n, *values):
    for i in range(n):
        for value in values:
            print(value)
        print()

print_n_times(3, "안녕하세요", "즐거운", "파이썬 프로그래밍")
print()

#------------------------------------------------------------------

# P.279 기본 매개변수

def print_n_times(value, n=2):
    for i in range(n):
        print(value)

print_n_times("안녕하세요")
print()

#-------------------------------------------------------------------

# P.283 키워드 매개변수

def print_n_times(*values, n=2):
    for i in range(n):
        for value in values:
            print(value)
        print()

print_n_times("안녕하세요", "즐거운", "파이썬 프로그래밍", n=3)
print()

#----------------------------------------------------------------------

# P.283 여러 함수 호출 형태

def test(a,b=10,c=100):
    print(a+b+c)

test(10,20,30)
test(a=10, b=100, c=200)
test(c=10, a=100, b=200)
test(10,c=200)
print()

#--------------------------------------------------------------------

# P.285 자료 없이 리턴하기

def return_test():
    print("A 위치입니다.")
    return
    print("B 위치입니다.")

return_test()
print()

#---------------------------------------------------------------

# P.286 자료와 함께 리턴하기

def return_test():
    return 100

return_test()

value = return_test()
print(value)
print()

#----------------------------------------------------------

# P.286 아무것도 리턴하지 않았을 때의 리턴값

def return_test():
    return

value = return_test()
print(value)