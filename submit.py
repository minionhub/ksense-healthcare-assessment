import requests

API_KEY = "ak_516fc35cb1d0ab16dbb87bf076eb877e3177c678045d5477"

data = {
    "high_risk_patients": [
        "DEMO002", "DEMO003", "DEMO007", "DEMO009", "DEMO011",
        "DEMO012", "DEMO017", "DEMO018", "DEMO020", "DEMO021",
        "DEMO023", "DEMO027", "DEMO028", "DEMO030", "DEMO034",
        "DEMO036", "DEMO038", "DEMO042", "DEMO045", "DEMO049"
    ],
    "fever_patients": [
        "DEMO002", "DEMO011", "DEMO012", "DEMO020", "DEMO021", "DEMO030", "DEMO042"
    ],
    "data_quality_issues": [
        "DEMO004", "DEMO006", "DEMO014", "DEMO019", "DEMO024", "DEMO029", "DEMO037", "DEMO047"
    ]
}

response = requests.post(
    "https://assessment.ksensetech.com/api/submit-assessment",
    headers={
        "x-api-key": API_KEY,
        "Content-Type": "application/json"
    },
    json=data
)

print("Response:")
print(response.status_code)
print(response.json())
