from pypdf import PdfReader
import streamlit as st
import base64

# Page setting
st.set_page_config(page_title="Resume Analyzer", layout="wide")

# Background setup
st.markdown(
    """
<style>
    /* dark purple background */
    .stApp {
        background-color: #b5a3ff;
        color: #000000;
    }

    /* header */
    header[data-testid="stHeader"] {
        background-color: #b5a3ff;
    }

    /* upload box normal size */
    [data-testid="stFileUploader"] {
        max-width: 600px;
        margin: auto;
    }

    /* upload box styling */
    [data-testid="stFileUploader"] section {
        background-color: #ffffff;
        border: 2px dashed #4c1d95;
        border-radius: 12px;
        color: #000000;
    }

    /* upload box ke andar ka text black aur bold */
    [data-testid="stFileUploader"] label,
    [data-testid="stFileUploader"] small,
    [data-testid="stFileUploader"] span,
    [data-testid="stFileUploader"] div {
        color: #000000 !important;
        font-weight: bold !important;
    }

    /* browse button */
    [data-testid="stFileUploader"] button {
        background-color: #5b21b6;
        color: #ffffff !important;
        font-weight: bold;
        border: none;
    }

    /* result card */
    .light-card {
        background-color: #ffffff;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #8b5cf6;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin-bottom: 15px;
    }
</style>
""",
    unsafe_allow_html=True,
)

# company data
COMPANY_DATA = {
    "company_name": " ",
    "important_skills": ["html", "css", "javascript", "git", "api", "sql"],
    "optional_skills": [
        "react",
        "node",
        "angular",
        "vue",
        "flutter",
        "react native",
        "android",
        "kotlin",
        "php",
        "laravel",
        "asp.net",
        "java",
        "salesforce",
        "ui",
        "ux",
        "shopify",
    ],
    "remove_items": [
        "father name",
        "marital status",
        "hobbies",
        "declaration",
        "religion",
    ],
}


# Analyzer function
def analyze_resume(pdf_file):
    reader = PdfReader(pdf_file)
    resume_text = ""
    for page in reader.pages:
        text = page.extract_text()
        if text:
            resume_text = resume_text + text + " "

    resume_lower = resume_text.lower()

    matched_list = []
    add_list = []
    remove_list = []

    # Check important skills
    imp_matched = 0
    for skill in COMPANY_DATA["important_skills"]:
        if skill in resume_lower:
            matched_list.append(skill.upper())
            imp_matched = imp_matched + 1
        else:
            add_list.append(skill.upper())

    # Optional skills
    opt_matched = 0
    for skill in COMPANY_DATA["optional_skills"]:
        if skill in resume_lower:
            matched_list.append(skill.upper())
            opt_matched = opt_matched + 1

    if opt_matched < 3:
        kitni_aur = 3 - opt_matched
        add_list.append(
            f"Any {kitni_aur} tech from (React, Flutter, Node, PHP, Java)"
        )

    # Check remove items
    for item in COMPANY_DATA["remove_items"]:
        if item in resume_lower:
            remove_list.append(item.title())

    # Count percentage
    total_target = len(COMPANY_DATA["important_skills"]) + 3
    opt_count_for_score = 3 if opt_matched > 3 else opt_matched
    percentage = int(((imp_matched + opt_count_for_score) / total_target) * 100)
    return percentage, matched_list, add_list, remove_list


# Screen UI
st.markdown(
    "<h1 style='text-align: center; color: #000000; font-weight: bold;'>AI Resume Analyzer</h1>",
    unsafe_allow_html=True,
)
st.markdown(
    "<p style='text-align: center; color: #000000; font-weight: bold;'></p>",
    unsafe_allow_html=True,
)
st.write("")

# Upload PDF
uploaded_pdf = st.file_uploader("Upload PDF ", type=["pdf"])

if uploaded_pdf is not None:
    # analyze
    score, matched, to_add, to_remove = analyze_resume(uploaded_pdf)

    st.write("---")

    # Left side (Results) & Right side (Resume Preview)
    col1, col2 = st.columns([1.1, 1])

    with col1:
        # Score Circular Ring (Thoda bada circle)
        st.markdown(
            f"""
            <div style="display: flex; flex-direction: column; align-items: center; justify-content: center; margin-bottom: 25px;">
                <div style="
                    width: 230px;
                    height: 230px;
                    border-radius: 50%;
                    background: conic-gradient(#f59e0b {score}%, #fef3c7 {score}% 100%);
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    box-shadow: 0 4px 12px rgba(0,0,0,0.15);
                ">
                    <div style="
                        width: 175px;
                        height: 175px;
                        border-radius: 50%;
                        background-color: #b5a3ff;
                        display: flex;
                        align-items: center;
                        justify-content: center;
                    ">
                        <span style="font-size: 54px; font-weight: bold; color: #b45309;">{score}%</span>
                    </div>
                </div>
                <p style="margin-top: 12px; font-weight: bold; color: #000000; font-size: 20px;">Resume Match Score</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Green if it match
        matched_text = ", ".join(matched) if matched else "not found any main skills"
        st.markdown(
            f"""
            <div class="light-card" style="border-left: 5px solid #16a34a;">
                <h4 style="color: #15803d; margin-top:0; font-weight: bold;">Matched Skills</h4>
                <p style="color: #000000; font-weight: bold; margin-bottom:0;">{matched_text}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Adding in resume
        add_text = (
            "<br>• ".join(to_add)
            if to_add
            else "All skills are matched"
        )
        if to_add:
            add_text = "• " + add_text
        st.markdown(
            f"""
            <div class="light-card" style="border-left: 5px solid #d97706;">
                <h4 style="color: #b45309; margin-top:0; font-weight: bold;">What to Add</h4>
                <p style="color: #000000; font-weight: bold; margin-bottom:0;">{add_text}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Red if not match and remove from resume
        remove_text = (
            ", ".join(to_remove)
            if to_remove
            else "There is nothing to remove in the resume"
        )
        st.markdown(
            f"""
            <div class="light-card" style="border-left: 5px solid #dc2626;">
                <h4 style="color: #b91c1c; margin-top:0; font-weight: bold;">What to Remove</h4>
                <p style="color: #000000; font-weight: bold; margin-bottom:0;">{remove_text}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        # Display Full Uploaded Resume without scrolling
        uploaded_pdf.seek(0)
        base64_pdf = base64.b64encode(uploaded_pdf.read()).decode("utf-8")
        pdf_display = f"""
            <div style="background: white; padding: 10px; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.15);">
                <iframe src="data:application/pdf;base64,{base64_pdf}#view=Fit&toolbar=0&navpanes=0&scrollbar=0" width="100%" height="820px" type="application/pdf" style="border: none; border-radius: 8px;"></iframe>
            </div>
        """
        st.markdown(pdf_display, unsafe_allow_html=True)
