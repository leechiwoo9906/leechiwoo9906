# 본 파일은 Python 학습자료에서 배운 내용을 복습하는 공간입니다. 
# 학습자료에서 나온 예시를 먼저 구현하고 예시를 바탕으로 변형하여 실습하였습니다. 
# 예시 코드는 "#" 로 표시하였고 그 외에는 학습을 바탕으로 복습한 변형 코드입니다. 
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

