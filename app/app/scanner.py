
# AmanData Sudan
# Privacy Scanner - Field Risk Detection

SENSITIVE_FIELDS = {
    "Personal Information": [
        "name", "full_name", "first_name", "last_name",
        "phone", "telephone", "mobile", "email",
        "address", "national_id", "id_number",
        "date_of_birth"
    ],
    "Health Information": [
        "diagnosis", "medical_condition", "health_status",
        "disability", "medical_history", "medication"
    ],
    "Protection Information": [
        "gbv", "violence", "protection_case",
        "survivor", "referral", "case_number"
    ],
    "Arabic Personal Information": [
        "الاسم", "رقم الهاتف", "الهاتف", "البريد الإلكتروني",
        "العنوان", "الرقم الوطني", "تاريخ الميلاد"
    ],
    "Arabic Health Information": [
        "التشخيص", "الحالة الصحية", "الإعاقة",
        "التاريخ المرضي", "الدواء"
    ],
    "Arabic Protection Information": [
        "العنف", "الحماية", "الناجية",
        "إحالة", "رقم الحالة"
    ]
}


def scan_fields(columns):
    """
    Identify potentially sensitive fields using field names.

    This is a preliminary screening tool, not a complete
    personal-data detection or legal compliance assessment.
    """

    results = []

    for column in columns:
        field_name = str(column).strip()
        normalized_name = field_name.lower()

        matched_categories = []

        for category, keywords in SENSITIVE_FIELDS.items():
            for keyword in keywords:
                if keyword.lower() in normalized_name:
                    matched_categories.append(category)
                    break

        if matched_categories:
            results.append({
                "field": field_name,
                "risk_level": "High",
                "categories": matched_categories,
                "recommendation": (
                    "Review necessity, access permissions, "
                    "data minimization and retention."
                )
            })

    return results
