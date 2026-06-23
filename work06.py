# เรียงลำดับ
from turtle import position


score = [13, 5, 8, 1, 10, 10, 3, 7, 10] #ต้นฉบับ

score_copy = score.copy() #เรียงจากน้อยไปมาก
# score_copy.sort(reverse=True) #เรียงจากมากไปน้อย

#การหาตำแหน่งของข้อมูลใน List
# if 10 in score:
#     position = score.index(10)
#     print(score_copy)
# print("คะแนน 10 อยู่ที่ตำแหน่ง", position)

#การนับจำนวนซ้ำของข้อมูลใน List
count_10 = score_copy.count(10)
# print("คะแนน 10 มีจำนวน", count_10, "ครั้ง")

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
nums_copy = numbers.copy()
nums_copy.reverse()
# nums_sort = nums_copy.sort(reverse=True)
print(id(nums_copy))
print(id(numbers))