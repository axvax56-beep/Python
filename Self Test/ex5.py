# chapter 4. 직접 해보는 손코딩

# P.196 리스트 연산
list_a = [1,2,3]
list_b = [4,5,6]

# print("#리스트")
# print("list_a: ", list_a)
# print("list_b: ", list_b)
# print()

# # 기본 연산자

# print("#기본 연산자")
# print("list_a + list_b=", list_a + list_b)
# print("list_a*3= ", list_a*3)
# print()

# # 함수
# print("#길이 구하기")
# print("len(list_a)=", len(list_a))

# P.198 리스트에 요소 추가하기

# list_a = [1,2,3]

# print("#리스트 뒤에 요소 추가하기")
# list_a.append(4)
# list_a.append(5)
# print(list_a)
# print()

# # 리스트 중간에 요소 추가하기
# list_a.insert(0,10)
# print(list_a)

# # P.202 리스트 요소 하나 제거하기
# list_a = [0,1,2,3,4,5]

# del list_a[1]
# print(list_a)

# list_a.pop(2)
# print(list_a)

# # P.209 for 반복문과 리스트

# array =[273,32,103,57,52]

# for e in array:
#     print(e)

# # P.210 2차원 리스트에 반복문 한번 사용하기
# list_of_list = [[1,2,3], [4,5,6,7], [8,9]]

# for item in list_of_list:
#     print(item)

# P.211 2차원 리스트에 반복문 두번 사용하기

# list_of_list = [[1,2,3], [4,5,6,7], [8,9]]

# for items in list_of_list:
#     for item in items:
#         print(items)


# P.214 마무리

# 문제 2.
# numbers = [273, 103, 5, 32, 65, 9, 72, 800, 99]

# for number in numbers:
#     if number >= 100:
#         print("- 100 이상의 수:", number)

# 문제 3.
# numbers = [273, 103, 5, 32, 65, 9, 72, 800, 99]
# for number in numbers:
#     if number%2 == 0:
#         print(number,"는 짝수입니다.")
#     else:
#         print(number, "는 홀수입니다.")

# numbers = [273, 103, 5, 32, 65, 9, 72, 800, 99]
# for number in numbers:
#     print(number,"는", len(str(number)),"자릿수입니다.")

# 문제 4.
# numbers = [1,2,3,4,5,6,7,8,9]
# output = [[], [], []]

# for number in numbers:
#     output[(number+2)%3].append(number)
# print(output)

# 문제 5.
# numbers = [1,2,3,4,5,6,7,8,9]

# for i in range(0, len(numbers)//2):
#     j = i*2 +1
#     print(f"i = {i}, j ={j}")
#     numbers[j] = numbers[j]**2

# print(numbers)

# P. 219 딕셔너리의 요소에 접근하기

# dictionary = {"name": "7D 건조 망고", "type":"당절임", "ingredient":["망고", "설탕", "메타중아황산나트륨","치자황색소"], "origin":"필리핀"}

# print("name:", dictionary["name"])
# print("type:", dictionary["type"])
# print("ingredient:", dictionary["ingredient"])
# print("origin:", dictionary["origin"])
# print()

# dictionary["name"] = "8D 건조 망고"
# print("name:", dictionary["name"])

# P. 222 딕셔너리 요소에 추가하기

# dictionary = {}

# print(dictionary)

# dictionary["name"] = "새로운 이름"
# dictionary["head"] = "새로운 정신"
# dictionary["body"] = "새로운 몸"

# print(dictionary)

# P. 222 딕셔너리 요소 제거하기

# dictionary = {"name":"7D 건조 망고", "type":"당절임"}
# print(dictionary)

# del dictionary["name"]
# del dictionary["type"]

# print(dictionary)

# P. 224 키가 존재하는지 확인하고 값에 접근하기
# dictionary = {"name": "7D 건조 망고", "type":"당절임", "ingredient":["망고", "설탕", "메타중아황산나트륨","치자황색소"], "origin":"필리핀"}

# key = input("접근하고 하는 키 입력: ")

# if key in dictionary:
#     print(dictionary[key])
# else:
#     print("존재하지 않는 키입니다.")

# P. 225 키가 존재하지 않을 떄 None을 출력하는지 확인하기
# dictionary = {"name": "7D 건조 망고", "type":"당절임", "ingredient":["망고", "설탕", "메타중아황산나트륨","치자황색소"], "origin":"필리핀"}
# value = dictionary.get("존재하지 않는 키")
# print("값:", value)

# if value == None:
#     print("존재하지 않는 키입니다.")

# P. 226 for 반복문과 딕셔너리
# dictionary = {"name": "7D 건조 망고", "type":"당절임", "ingredient":["망고", "설탕", "메타중아황산나트륨","치자황색소"], "origin":"필리핀"}

# for key in dictionary:
#     print(key,":", dictionary[key])

# 마무리

# 문제 2.

# pets = [{"name":"구름", "age":5},{"name":"초코", "age":3},{"name":"아지", "age":1},{"name":"호랑이", "age":1}]

# print('# 우리 동네 애완 동물들')

# for pet in pets:
#     print(pet["name"],str(pet["age"])+"살")

# 문제 3.

# numbers = [1,4,5,3,6,7,8,5,7,8,9,2,4,7,9,5,4,5,3,7,2,6,9,5,4,2,8]
# counter = {}

# for number in numbers:
#     if number in counter:
#         counter[number] += 1
#     else:
#         counter[number] = 1

# print(counter)

# 문제 4.

# character = {"name":"기사", "level":12, "items":{"sword":"불꽃의 검", "armor":"풀플레이트"}, "skill": ["베기", "세게 베기", "아주 세게 베기"]}

# for key in character:
#     if type(character[key]) is dict:
#         for s_key in character[key]:
#             print(s_key,":", character[key][s_key])
#     elif type(character[key]) is list:
#         for item in character[key]:
#             print(key, ":", item)
#     else:
#         print(key, ":", character[key])