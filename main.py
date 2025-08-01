import requests
import time
import json

API_KEY = "ak_516fc35cb1d0ab16dbb87bf076eb877e3177c678045d5477"
BASE_URL = "https://assessment.ksensetech.com/api"
HEADERS = {"x-api-key": API_KEY}

def parse_bp(bp):
    if not isinstance(bp, str) or "/" not in bp:
        return None, None
    systolic, diastolic = bp.split("/")
    try:
        sys_val = int(systolic) if systolic else None
    except:
        sys_val = None
    try:
        dia_val = int(diastolic) if diastolic else None
    except:
        dia_val = None
    return sys_val, dia_val

def score_bp(systolic, diastolic):
    if systolic is None or diastolic is None:
        return 0
    if systolic < 120 and diastolic < 80:
        return 1
    if 120 <= systolic <= 129 and diastolic < 80:
        return 2
    if (130 <= systolic <= 139) or (80 <= diastolic <= 89):
        return 3
    if systolic >= 140 or diastolic >= 90:
        return 4
    return 0

def score_temp(temp):
    try:
        t = float(temp)
        if t <= 99.5:
            return 0
        elif 99.6 <= t <= 100.9:
            return 1
        elif t >= 101.0:
            return 2
    except:
        return 0
    return 0

def score_age(age):
    try:
        a = int(age)
        if a < 40:
            return 1
        elif 40 <= a <= 65:
            return 1
        elif a > 65:
            return 2
    except:
        return 0
    return 0

def fetch_patients():
    patients = []
    page = 1
    while True:
        try:
            response = requests.get(f"{BASE_URL}/patients?page={page}&limit=20", headers=HEADERS)
            if response.status_code == 429:
                time.sleep(1)
                continue
            if response.status_code in (500, 503):
                time.sleep(0.5)
                continue
            data = response.json()
            patients.extend(data["data"])
            if not data["pagination"]["hasNext"]:
                break
            page += 1
        except:
            time.sleep(0.5)
    return patients

def assess(patients):
    high_risk_patients = []
    fever_patients = []
    data_quality_issues = []

    for patient in patients:
        pid = patient.get("patient_id")
        bp = patient.get("blood_pressure")
        temp = patient.get("temperature")
        age = patient.get("age")

        systolic, diastolic = parse_bp(bp)
        bp_score = score_bp(systolic, diastolic)
        temp_score = score_temp(temp)
        age_score = score_age(age)
        total_risk = bp_score + temp_score + age_score

        if total_risk >= 4:
            high_risk_patients.append(pid)
        try:
            if float(temp) >= 99.6:
                fever_patients.append(pid)
        except:
            pass
        if (systolic is None or diastolic is None or not isinstance(age, int) or not isinstance(temp, (int, float))):
            data_quality_issues.append(pid)

    return {
        "high_risk_patients": high_risk_patients,
        "fever_patients": fever_patients,
        "data_quality_issues": data_quality_issues
    }

def main():
    patients = fetch_patients()
    result = assess(patients)
    print(json.dumps(result, indent=2))

    # Optional submission:
    # requests.post(f"{BASE_URL}/submit-assessment", headers={**HEADERS, "Content-Type": "application/json"}, json=result)

if __name__ == "__main__":
    main()
