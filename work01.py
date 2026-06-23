# if - else
# try:
#     a = int(input("ป้อนตัวเลข: "))

#     if a > 10:
#         print("มากกว่า 10")
#     else:
#         print("น้อยกว่าหรือเท่ากับ 10")

# except ValueError:
#     print("ป้อนค่าผิดพลาด!!")

a = int(input("ป้อนตัวเลข: "))
if a > 10:
    print("มากกว่า 10")  
elif a < 0:
    print("ติดลบ")
else:    
    print("อยู่ระหว่าง 0 ถึง 9")