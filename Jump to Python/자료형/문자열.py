# 본 파일은 Python 학습자료에서 배운 내용을 복습하는 공간입니다. 
# 학습자료에서 나온 예시를 먼저 구현하고 예시를 바탕으로 변형하여 실습하였습니다. 
# 예시 코드 및 주의해야 할 점은 "#" 로 표시하였고 그 외에는 학습을 바탕으로 복습한 변형 코드입니다. 
# 출처 : 점프 투 파이썬 (박응용, 위키독스) https://wikidocs.net/13

'''I am Iron man'''
"""I am Iron man""" # 3개의 큰, 작은 따음표까지 가능

Stark = '"I am Iron Man" he says'
print(Stark)

Stark = '"I\'m Iron Man" \n he says'
print(Stark)

Stark = ''' 
I am Iron Man
he says
'''             # 큰 따음표도 가능
print(Stark)

head = 'I'
tail = 'am Iron Man'
print(head + tail)

a = "Tony Stark"
print(a * 2)

a = "I am Iron Man"
print(len(a))
print(a[6])
print(a[8])
print(a[-3])
b = a[5] + a[6] + a[7] + a[8] + a[9] + a[10] + a[11] + a[12]
print(b)
print(a[:13])

a = "I love you %d" % 3000 # 정수
print(a)

number = 3000
string = '3000'
a = "I love you %d" % number # %d 는 정수
a = "I love you %s" % string # %s 는 문자열
print(a)

a = "I love you {0}".format(3000)
print(a)

number = 3000
a = "I love you {0}".format(number) 
print(a)

name = 'Lee'
age = 28
print(f'제 이름은 {name} 입니다, 나이는 {age} 입니다.')
print(f'내년에 {name} 은 {age + 1} 살 입니다.')

d = {"name" : "Lee", "age" : 28}
print(f'제 이름은 {d["name"]} 입니다. 나이는 {d["age"]} 입니다.')
# 딕셔너리를 이용한 f 문자열 포매팅을 사용할때 f' 와 문자열의' 가 중복되지 않게 사용하기

pi = 3.141592
print(f'{pi:0.2f}')

a = "Tony Stark"
print(a.count("a"))

a = "I love you in every universe"
print(a.find("l"))
print(a.find("x")) # ex
print(a.index("v"))
print(a.index("r"))
# find와 index 의 차이는 a 에 없는 문자를 넣어서 출력할 경우
# find : - 1 출력, index : 오류 출력

a = ",".join('Tony')
print(a)
b = ",".join(['S', 't', 'a', 'r', 'k'])
print(b)

a = "Tony Stark"
print(a.upper()) # 소문자를 대문자로 바꾸기
print(a.lower()) # 대문자를 소문자로 바꾸기

a = "I am inevitable"
print(a.replace("inevitable", "Iron Man"))

a = "I am always angry"
print(a.split())
b = "H:u:l:k"
print(b.split(':'))