# String Methods
call_sign = "   Alpha Bravo Charlie   "
massage = "EMERGENCY"

#การจัดการ Whitespace
clean_call_sign = call_sign.strip()
#print(clean_call_sign)

#การเปลี่ยนตัวอักษร
upper_clean_call_sign = clean_call_sign.upper()
lower_massage = massage.lower()
print(upper_clean_call_sign)
print(lower_massage)

#ตรวจสอบตัวอักษร
if "emergency" in lower_massage:
    print("พบ emergency")