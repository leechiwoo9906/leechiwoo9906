# 본 파일은 Python 학습자료에서 배운 내용을 복습하는 공간입니다. 
# 학습자료에서 나온 예시를 먼저 구현하고 예시를 바탕으로 변형하여 실습하였습니다. 
# 예시 코드 및 주의해야 할 점은 "#" 로 표시하였고 그 외에는 학습을 바탕으로 복습한 변형 코드입니다. 
# 출처 : 점프 투 파이썬 (박응용, 위키독스) https://wikidocs.net/14

a = ["Iron Man", "Captain", "Thor", "Hulk", "Black Widow", 'Hawkeye']
b = a[:2]
c = a[3:5]
print(a[0:3])
print(b)
print(c)

a = ["Iron Man", "Captain", "Thor"]
b = ["Hulk", "Black Widow", "Hawkeye"]
print(a + b)   # 덧셈
print(a * 4)   # 반복
print(len(a))   # 길이
a[2] = "Loky"   # 수정
print(a)
del a[1]   # 삭제
print(a)
del a[1:2]
print(a) # 슬라이싱 기법 삭제

a = ["Iron Man", "Captain", "Thor"]
a.append("Hulk")
print(a)
a.append(["Black Widow", "Hawkeye"]) # 리스트에 리스트를 추가하기
print(a)