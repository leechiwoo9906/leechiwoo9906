# 본 파일은 Python 학습자료에서 배운 내용을 복습하는 공간입니다. 
# 학습자료에서 나온 예시를 먼저 구현하고 예시를 바탕으로 변형하여 실습하였습니다. 
# 예시 코드 및 주의해야 할 점은 "#" 로 표시하였고 그 외에는 학습을 바탕으로 복습한 변형 코드입니다. 
# 출처 : 점프 투 파이썬 (박응용, 위키독스) https://wikidocs.net/15

t1 = (1, 2, 3, 'a', 'b', 'c')
del t1[2] # 삭제

t1 = (1, 2, 3, 'a', 'b', 'c')
t1[1] = 4 # 변경
print(t1) 
# 튜플은 삭제나 변경이 불가능, 오류 발생

# Traceback (most recent call last):
#  File "d:\ChiwooLee\leechiwoo9906\Jump to Python\자료형\튜플.py", line 7, in <module>
#    del t1[2] / t1[1] = 4
#        ~~^^^   ~~^^^
# TypeError: 'tuple' object doesn't support item deletion

t1 = (1, 2, 3, 'a', 'b', 'c')
print(t1[4]) # 인덱싱
print(t1[:3]) # 슬라이싱

t2 = (4, 5, 'd', 'e')
print(t2 * 3) # 곱하기
print(len(t2)) # 길이