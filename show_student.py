students = ["ນ້ອຍນາ","ສຸດາລັດ","ປາລິຕາ","ໂດນັດ","ໝວຍ"]

print("--- ລາຍຊື່ນັກສຶກສາ ---")
for i in range(len(students)):
    print(f"ຜູ້ທີ່ {i+1}: {students[i]}")
my_name = "ນ້ອຍນາ"
for s in students:
    print(s)
    if s == my_name:
        print(">> ນີ້ເເມ່ນຊື່ເຮົາ ຂ້າມໄປຮອບຕໍ່ໄປ (continue)")
        continue
    print(s)