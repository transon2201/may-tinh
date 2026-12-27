def tinh_bmi(can_nang, chieu cao) :
    return can_nang / chieu_cao**2

def phan_loai(bmi) : 
    if bmi < 18.5 :
        return "Thiếu cân"
    elif bmi < 23 :
        return "Bình Thường"
    return "Thừa cân"

kg = float(input("Cân Nặng : "))
m = float(input('Chiều cao: "))
bmi = tinh_bmi (kg, m)
print("BMI: ",round(bmi, 1)," - ",phan_loai(bmi))
