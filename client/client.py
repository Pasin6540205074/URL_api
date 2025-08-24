import requests

BASE_URL = "http://127.0.0.1:8000"

def fetch_province_data(province_name: str, amphure_count: int):
    resp = requests.get(f"{BASE_URL}/province/{province_name}?limit={amphure_count}")
    data = resp.json()

    if "จังหวัด" not in data:
        print("เกิดข้อผิดพลาด:", data)
        return

    print(f"\nจังหวัด: {data['จังหวัด']}")
    print(f"มีอำเภอทั้งหมด {data['จำนวนอำเภอทั้งหมด']} อำเภอ")
    print(f"คุณร้องขอ {data['จำนวนที่ร้องขอ']} อำเภอ")
    print(f"แสดงจริง {data['อำเภอที่แสดงจริง']} อำเภอ\n")

    for a in data["ข้อมูล"]:
        print(f"- อำเภอ {a['อำเภอ']} ({a['จำนวนตำบล']} ตำบล)")
        for t in a["ตำบล"]:
            print(f"   - {t['ชื่อตำบล']} (รหัสไปรษณีย์ {t['รหัสไปรษณีย์']})")
        print("")

if __name__ == "__main__":
    province = input("กรุณาพิมพ์ชื่อจังหวัด : ")
    amphure_count = int(input("ต้องการแสดงกี่อำเภอ: "))
    fetch_province_data(province, amphure_count)
