# Aşağıdaki öğrenci bilgilerini dictionary listesinde saklayınız.
    # 101 Yiğit Bilgi 2010 (40,80,90)
    # 102 Ada Bilgi   2012 (80,80,80)
    # 103 Çınar Turan 2017 (70,70,70)


students = {
    101: {
        "Ad": "Yiğit",
        "Soyad": "Bilgi",
        "DoğumYılı": 2010,
        "notlar": (40, 80, 90),
    },
    102: {
        "Ad": "Ada",
        "Soyad": "Bilgi",
        "DoğumYılı": 2012,
        "notlar": (80, 80, 80),
    },
    103: {
        "Ad": "Çınar",
        "Soyad": "Turan",
        "DoğumYılı": 2017,
        "notlar": (70, 70, 70),
    },
}

# Klavyeden girilen öğrenci numarasına göre aşağıdaki cümleyi yazdırınız.
# 101 numaralı Yiğit Bilgi ismindeki öğrencinin yaşı 14 ve not ortalaması 70.

studentNumber = int(input("Öğrenci numaranız: "))
student = students[studentNumber]
average = (student["notlar"][0] + student["notlar"][1] + student["notlar"][2]) / 3

print(
    f"{studentNumber} numaralı {student['Ad']} {student['Soyad']} ismindeki öğrencinin yaşı {2026 - student['DoğumYılı']} ve not ortalaması {average}"
)