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

a = [1, 5, 3, 2, 4]
b =['a', 'd', 'c', 'b']
a.sort() # 리스트 요소를 순서대로 정렬
b.sort() # 숫자, 알파벳도 정렬 가능
print(a)
print(b)

a = [1, 5, 3, 2, 4]
a.reverse()
print(a)

a = [1, 5, 3, 2, 4]
print(a.index(3))

a = [1, 2, 3, 4, 5]
a.insert(0,7) # 숫자를 0부터 센다. 0번째 자리
a.insert(3, 8) 
print(a)

a = [1, 2, 3, 4, 5]
a.remove(3)
print(a)

a = [1, 2, 3, 4, 5]
a.pop(3) #3 번째 자리
print(a)

a = [1, 2, 3, 4, 5, 2, 3, 2]
print(a.count(2))

a = [1, 2, 3, 4, 5]
a.extend([6, 7]) # 리스트 a 를 확장하기 위한 코드
print(a)
b = [8, 9]
a.extend(b) # 확장된 a 리스트에 b 리스트를 추가로 확장
print(a)