# p.461 객체 만들기
students = [ 
    {"name":"윤인성", "korean":87, "math":98, "english":88, "science":95},
    {"name":"연하진", "korean":92, "math":98, "english":96, "science":98},
    {"name":"구지연", "korean":76, "math":96, "english":94, "science":90},
    {"name":"나선주", "korean":98, "math":92, "english":96, "science":92},
    {"name":"윤아린", "korean":95, "math":98, "english":98, "science":98},
    {"name":"윤명월", "korean":64, "math":88, "english":92, "science":92}
]

print('이름', '총점', '평균', sep='\t')
for student in students:
    score_sum = student["korean"] + student['math'] +\
        student['english'] + student['science']
    score_average = score_sum/4

    print(student["name"], score_sum, score_average, sep ='\t')
print()

# p.462 객체를 만드는 함수(1)
def create_student(name, korean, math, english, science):
    return{
        "name":name,
        "korean":korean,
        "math":math,
        "english":english,
        "science":science
    }

students = [
    create_student("윤인성",87,98,88,95),
    create_student("연하진",92,98,96,98),
    create_student("구지연",76,96,94,90),
    create_student("나선주",98,92,96,92),
    create_student("윤아린",95,98,98,98),
    create_student("윤명월",64,88,92,92),
]

print("이름", "총점", "평균", sep ='\t')
for student in students:
    score_sum = student["korean"] + student['math'] +\
        student['english'] + student['science']
    score_average = score_sum/4

    print(student["name"], score_sum, score_average, sep ='\t')
print()

# p.464 객체를 처리하는 함수(2)
def create_student(name, korean, math, english, science):
    return{
        "name":name,
        "korean":korean,
        "math":math,
        "english":english,
        "science":science
    }

def student_get_sum(student):
    return student["korean"] + student['math'] +\
        student['english'] + student['science']

def student_get_average(student):
    return student_get_sum(student) / 4

def student_to_string(student):
    return "{}\t{}\t{}".format(
    student["name"],
    student_get_sum(student),
    student_get_average(student))

students = [
    create_student("윤인성",87,98,88,95),
    create_student("연하진",92,98,96,98),
    create_student("구지연",76,96,94,90),
    create_student("나선주",98,92,96,92),
    create_student("윤아린",95,98,98,98),
    create_student("윤명월",64,88,92,92),
]

print("이름", "총점", "평균", sep='\t')
for student in students:
    print(student_to_string(student))
print()

class Student:
    def __init__(self, name, korean, math, english, science):
        self.name = name
        self.korean = korean
        self.math = math
        self.english = english
        self.science = science

students = [
    Student("윤인성",87,98,88,95),
    Student("연하진",92,98,96,98),
    Student("구지연",76,96,94,90),
    Student("나선주",98,92,96,92),
    Student("윤아린",95,98,98,98),
    Student("윤명월",64,88,92,92),
]

students[0].name
students[0].korean
students[0].math
students[0].english
students[0].science
print()

class Student:
    def __init__(self, name, korean, math, english, science):
        self.name = name
        self.korean = korean
        self.math = math
        self.english = english
        self.science = science

students = [
    Student("윤인성",87,98,88,95),
    Student("연하진",92,98,96,98),
    Student("구지연",76,96,94,90),
    Student("나선주",98,92,96,92),
    Student("윤아린",95,98,98,98),
    Student("윤명월",64,88,92,92),
]

students[0].name
students[0].korean
students[0].math
students[0].english
students[0].science
print()

class Student:
    def __init__(self, name, korean, math, english, science):
        self.name = name
        self.korean = korean
        self.math = math
        self.english = english
        self.science = science

    def get_sum(self):
        return self.korean + self.math +\
            self.english + self.science

    def get_average(self):
        return self.get_sum()/4
    
    def to_string(self):
        return "{}\t{}\t{}".format(\
            self.name,\
            self.get_sum(),\
            self.get_average())
    
students = [
    Student("윤인성",87,98,88,95),
    Student("연하진",92,98,96,98),
    Student("구지연",76,96,94,90),
    Student("나선주",98,92,96,92),
    Student("윤아린",95,98,98,98),
    Student("윤명월",64,88,92,92),
]

print("이름", "총점", "평균", sep ="\t")
for student in students:
    print(student.to_string())



# 서울 날씨 엑셀 데이터를 클래스를 사용하여 한줄데이터로 나타내기

class SeoulWeather:
    def __init__(self, month, average_tem, max_tem, min_tem, precipitation, hymidity):
        self.month = month
        self.average_tem = average_tem
        self.max_tem = max_tem
        self.min_tem = min_tem
        self.precipitation = precipitation
        self.hymidity = hymidity

    def to_string(self):
        return"{}: {}도, {}도, {}도, {}, {}".format(\
            self.month,\
            self.average_tem,\
            self.max_tem,\
            self.min_tem,\
            self.precipitation,\
            self.hymidity)

weathers = [
    SeoulWeather("1월", -1.5, 5, -8, '23mm', '62%'),
    SeoulWeather("2월", 1.2, -8, -5, '30mm', '60%'),
    SeoulWeather("3월", 6.8, 15, -1, '45mm', '55%'),
    SeoulWeather("4월", 12.5, 21, 5, '70mm', '52%'),
    SeoulWeather("5월", 17.8, 26, 12, '95mm', '60%'),
    SeoulWeather("6월", 22.5, 29, 18, '150mm', '72%'),
    SeoulWeather("7월", 25.3, 32, 22, '330mm', '80%'),
    SeoulWeather("8월", 26.1, 34, 23, '270mm', '78%'),
    SeoulWeather("9월", 21, 28, 17, '120mm', '70%'),
    SeoulWeather("10월", 15, 22, 9, '60mm', '58%'),
    SeoulWeather("11월", 8.1, 15, 2, '45mm', '55%'),
    SeoulWeather("12월", 1, 7, -4, '28mm', '63%')
]

print("월", "평균기온", "최고기온", "최저기온", "강수량", "습도", "\t")
for weather in weathers:
    print(weather.to_string())