

import os
import sys

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CURRENT_DIR)

import streamlit as st
import pandas as pd
from scanner import scan_fields

st.set_page_config(
    page_title="AmanData Sudan",
    page_icon="🛡️",
    layout="wide"
)

language = st.sidebar.selectbox(
    "Language | اللغة",
    ["English", "العربية"]
)

arabic = language == "العربية"

st.title("🛡️ AmanData Sudan")
st.caption(
    "حماية البيانات وتعزيز الاستخدام المسؤول للتكنولوجيا"
    if arabic else
    "Protecting Data. Promoting Responsible Technology."
)

st.markdown("---")

st.subheader(
    "افحص ملف البيانات الخاص بك"
    if arabic else
    "Scan Your Data File"
)

st.info(
    "هذه أداة أولية لفحص أسماء الحقول، وليست ضماناً لاكتشاف كل البيانات الحساسة."
    if arabic else
    "This is an initial field-name screening tool, not a guarantee of detecting all sensitive data."
)

uploaded_file = st.file_uploader(
    "ارفع ملف XLSForm أو Excel أو CSV"
    if arabic else
    "Upload an XLSForm, Excel, or CSV file",
    type=["xlsx", "xls", "csv"]
)

if uploaded_file:
    try:
        filename = uploaded_file.name.lower()

        if filename.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            excel_file = pd.ExcelFile(uploaded_file)
            sheet_name = st.selectbox(
                "اختر ورقة العمل" if arabic else "Select worksheet",
                excel_file.sheet_names
            )
            df = pd.read_excel(excel_file, sheet_name=sheet_name)

        st.success(
            "تم تحميل الملف بنجاح"
            if arabic else
            "File uploaded successfully"
        )

        st.subheader(
            "معاينة أسماء الحقول"
            if arabic else
            "Field Names Preview"
        )

        st.write(list(df.columns))

        results = scan_fields(df.columns)

        st.subheader(
            "نتائج فحص الخصوصية"
            if arabic else
            "Privacy Scan Results"
        )

        if results:
            report = pd.DataFrame(results)

            st.warning(
                f"تم العثور على {len(results)} حقول محتملة الحساسية."
                if arabic else
                f"{len(results)} potentially sensitive fields identified."
            )

            if arabic:
                report = report.rename(columns={
                    "field": "اسم الحقل",
                    "risk_level": "مستوى المخاطر",
                    "categories": "التصنيف",
                    "recommendation": "التوصية"
                })

            st.dataframe(report, use_container_width=True)

            csv_data = report.to_csv(
                index=False
            ).encode("utf-8-sig")

            st.download_button(
                label="تنزيل تقرير الفحص"
                if arabic else
                "Download Privacy Report",
                data=csv_data,
                file_name="amandata_privacy_report.csv",
                mime="text/csv"
            )

        else:
            st.success(
                "لم يتم العثور على حقول مطابقة للقائمة الأولية."
                if arabic else
                "No fields matched the initial screening list."
            )

        st.caption(
            "تنبيه: لا ترفع بيانات المستفيدين الحقيقية إلى بيئة التجربة. استخدم بيانات اصطناعية أو مجهولة الهوية."
            if arabic else
            "Security note: Do not upload real beneficiary data to the prototype. Use synthetic or anonymized data."
        )

    except Exception as error:
        st.error(
            "تعذر قراءة الملف. تأكد من تنسيقه."
            if arabic else
            f"Unable to read the file: {error}"
        )

st.markdown("---")
st.caption(
    "AmanData Sudan | Responsible AI • Data Privacy • Humanitarian Innovation"
)

