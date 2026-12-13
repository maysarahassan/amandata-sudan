
import streamlit as st
import pandas as pd
import io

st.set_page_config(
    page_title="AmanData Sudan",
    page_icon="🛡️",
    layout="wide"
)

# Language selection
language = st.sidebar.selectbox(
    "Language | اللغة",
    ["English", "العربية"]
)

arabic = language == "العربية"

title = "أمان البيانات - السودان" if arabic else "AmanData Sudan"
subtitle = (
    "أداة أولية لفحص مخاطر الخصوصية في ملفات البيانات."
    if arabic else
    "An initial tool for identifying potential privacy risks in data files."
)

st.title("🛡️ " + title)
st.caption(subtitle)

st.markdown("---")

st.subheader(
    "ارفع ملفك للفحص" if arabic else "Upload a file for scanning"
)

uploaded_file = st.file_uploader(
    "اختر ملف XLSForm أو Excel أو CSV" if arabic
    else "Choose an XLSForm, Excel, or CSV file",
    type=["xlsx", "xls", "csv"]
)

# Possible sensitive field names
sensitive_terms = {
    "name": ["name", "full_name", "participant_name"],
    "phone": ["phone", "telephone", "mobile", "contact_number"],
    "address": ["address", "location", "residence"],
    "identity": ["national_id", "id_number", "identity_number"],
    "health": ["diagnosis", "medical_condition", "health_status"],
    "protection": ["gbv", "violence", "protection_case"],
    "arabic": ["الاسم", "رقم الهاتف", "العنوان", "الرقم الوطني",
               "الحالة الصحية", "العنف", "الحماية"]
}

if uploaded_file is not None:
    try:
        file_name = uploaded_file.name.lower()

        if file_name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        st.success(
            "تم تحميل الملف بنجاح" if arabic
            else "File uploaded successfully"
        )

        st.subheader(
            "نتائج الفحص" if arabic else "Scan Results"
        )

        results = []

        for column in df.columns:
            field = str(column).strip().lower()
            matched = []

            for category, terms in sensitive_terms.items():
                if any(term in field for term in terms):
                    matched.append(category)

            if matched:
                results.append({
                    "Field": column,
                    "Risk": "Potentially sensitive",
                    "Category": ", ".join(matched)
                })

        if results:
            st.warning(
                "تم العثور على حقول قد تكون حساسة."
                if arabic else
                "Potentially sensitive fields were identified."
            )
            report = pd.DataFrame(results)
            st.dataframe(report, use_container_width=True)

            csv_report = report.to_csv(index=False).encode("utf-8-sig")

            st.download_button(
                "تنزيل تقرير الفحص" if arabic else "Download Scan Report",
                data=csv_report,
                file_name="amandata_privacy_report.csv",
                mime="text/csv"
            )
        else:
            st.info(
                "لم يتم العثور على حقول مطابقة للقائمة الأولية."
                if arabic else
                "No fields matched the initial detection list."
            )

        st.caption(
            "تنبيه: هذه نسخة أولية تعتمد على أسماء الحقول فقط، "
            "ولا تضمن اكتشاف جميع البيانات الشخصية."
            if arabic else
            "Note: This prototype checks field names only and cannot guarantee detection of all personal data."
        )

    except Exception:
        st.error(
            "تعذر قراءة الملف. تأكد من صحة تنسيقه."
            if arabic else
            "Could not read the file. Please check its format."
        )

st.markdown("---")
st.caption("AmanData Sudan | Responsible Technology • Data Privacy • Humanitarian Innovation")
