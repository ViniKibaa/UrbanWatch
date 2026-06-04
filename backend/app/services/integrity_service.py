id="6uql4e"
from datetime import datetime

def generate_integrity(data):

    required = [
        "city",
        "temperature",
        "humidity"
    ]

    missing = []

    for field in required:
        if field not in data:
            missing.append(field)

    score = 100 - (len(missing) * 30)

    return {
        "valid": len(missing) == 0,
        "missing_fields": missing,
        "integrity_score": score,
        "generated_at": str(datetime.now())
    }
