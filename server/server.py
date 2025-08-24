from fastapi import FastAPI, HTTPException, Query
import requests

app = FastAPI(title="API จังหวัด-อำเภอ-ตำบล", version="1.0")

# URLs ของ JSON
PROVINCES_URL = "https://raw.githubusercontent.com/kongvut/thai-province-data/master/api_province.json"
AMPHURES_URL = "https://raw.githubusercontent.com/kongvut/thai-province-data/master/api_amphure.json"
TAMBONS_URL = "https://raw.githubusercontent.com/kongvut/thai-province-data/master/api_tambon.json"


@app.get("/")
def root():
    return {"ข้อความ": "API ข้อมูล จังหวัด > อำเภอ > ตำบล ของประเทศไทย"}


@app.get("/province/{province_name}")
def get_province(province_name: str, limit: int = Query(5, ge=1)):
    """ดึงข้อมูลจังหวัดตามชื่อภาษาไทย เช่น 'สกลนคร' พร้อมอำเภอและตำบล"""
    try:
        provinces = requests.get(PROVINCES_URL).json()
        amphures = requests.get(AMPHURES_URL).json()
        tambons = requests.get(TAMBONS_URL).json()

        # หา province_id จากชื่อจังหวัด
        province = next((p for p in provinces if p["name_th"] == province_name), None)
        if not province:
            raise HTTPException(status_code=404, detail=f"ไม่พบจังหวัด {province_name}")

        province_id = province["id"]

        # อำเภอทั้งหมดของจังหวัด
        amphures_in_province = [a for a in amphures if a["province_id"] == province_id]
        total_amphures = len(amphures_in_province)

        # จำกัดจำนวนอำเภอที่แสดง
        limited_amphures = amphures_in_province[:limit]

        result = []
        for a in limited_amphures:
            amphure_id = a["id"]
            tambons_in_amphure = [t for t in tambons if t["amphure_id"] == amphure_id]
            result.append({
                "อำเภอ": a["name_th"],
                "จำนวนตำบล": len(tambons_in_amphure),
                "ตำบล": [
                    {"ชื่อตำบล": t["name_th"], "รหัสไปรษณีย์": t["zip_code"]}
                    for t in tambons_in_amphure
                ]
            })

        return {
            "จังหวัด": province["name_th"],
            "จำนวนอำเภอทั้งหมด": total_amphures,
            "จำนวนที่ร้องขอ": limit,
            "อำเภอที่แสดงจริง": len(result),
            "ข้อมูล": result
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
