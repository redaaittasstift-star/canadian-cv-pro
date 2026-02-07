import streamlit as st
from fpdf import FPDF

# إعدادات واجهة التطبيق
st.set_page_config(page_title="Canadian Career Suite Pro", layout="centered")

st.title("🇨🇦 Canadian Career Suite Pro")
st.write("صاوب سيفي كندي كامل مكمول ومقبول في الـ ATS")

# --- المدخلات (Input Section) ---
with st.expander("1. المعلومات الشخصية (Contact Info)", expanded=True):
    name = st.text_input("الاسم الكامل")
    email = st.text_input("البريد الإلكتروني")
    phone = st.text_input("رقم الهاتف")
    location = st.text_input("المدينة (مثلاً: Casablanca, Morocco)")

with st.expander("2. الملخص المهني والخبرة (Professional Content)"):
    summary = st.text_area("الملخص المهني (أو لوح هنا الهضرة بالدارجة والذكاء غيقادها)")
    experience = st.text_area("التجارب المهنية (اذكر الشركة، المنصب، والتاريخ)")
    skills = st.text_area("المهارات (مثلاً: Painting, Teamwork, Time Management)")

with st.expander("3. الدراسة واللغات (Education & Languages)"):
    education = st.text_area("الدراسة والتكوين (مثلاً: Baccalaureate, Diploma)")
    languages = st.text_input("اللغات (مثلاً: Arabic, French, English)")

# --- زر المعالجة والتحميل ---
if st.button("صاوب السيفي PDF الآن"):
    if name and email:
        # إنشاء ملف PDF
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", 'B', 16)
        
        # Header
        pdf.cell(0, 10, name.upper(), ln=True, align='C')
        pdf.set_font("Arial", size=10)
        pdf.cell(0, 5, f"{location} | {phone} | {email}", ln=True, align='C')
        pdf.ln(10)

        # Sections Helper Function
        def add_section(header, body):
            pdf.set_font("Arial", 'B', 12)
            pdf.cell(0, 10, header.upper(), ln=True)
            pdf.set_font("Arial", size=11)
            pdf.multi_cell(0, 7, body)
            pdf.ln(5)

        # Adding Sections
        if summary: add_section("Professional Summary", summary)
        if skills: add_section("Core Competencies", skills)
        if experience: add_section("Professional Experience", experience)
        if education: add_section("Education", education)
        if languages: add_section("Languages", languages)

        # Save and Download
        file_name = f"CV_{name.replace(' ', '_')}.pdf"
        pdf.output(file_name)
        
        with open(file_name, "rb") as f:
            st.download_button(
                label="تحميل السيفي PDF 📥",
                data=f,
                file_name=file_name,
                mime="application/pdf"
            )
        st.success("السيفي واجد! تقدر تيليشارجي الـ PDF دابا.")
    else:
        st.error("عفاك دخل الاسم والإيميل على الأقل!")
