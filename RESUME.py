import streamlit as st
import docx2txt
from docx import Document

# ---------------- UI CONFIG ----------------
st.set_page_config(page_title="Resume Optimizer", layout="wide")

# ---------------- HEADER ----------------
st.markdown("""
    <h1 style='text-align: center; color: #4CAF50;'>
        🚀 AI Resume Optimizer (Smart & Clean UI)
    </h1>
    <hr>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.header("📌 Instructions")
    st.write("""
    1. Upload your resume (DOCX)  
    2. Paste job description  
    3. Click optimize  
    4. Download updated resume  
    """)

    st.info("💡 Tip: Use simple JD for better results")

# ---------------- INPUT SECTION ----------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Upload Resume")
    resume_file = st.file_uploader("Choose DOCX file", type=["docx"])

with col2:
    st.subheader("📄 Job Description")
    jd = st.text_area("Paste Job Description here", height=200)

# ---------------- SKILLS DB ----------------
skills_db = [
    "python","sql","excel","pandas","numpy",
    "machine learning","data analysis",
    "communication","teamwork","java","c++"
]

# ---------------- FUNCTIONS ----------------
def extract_keywords(text):
    text = text.lower()
    return [s for s in skills_db if s in text]

def optimize(text, keywords):
    return text + "\n\n🔥 ATS Keywords Added:\n" + ", ".join(keywords)

# ---------------- PROCESS ----------------
if resume_file and jd:

    resume_text = docx2txt.process(resume_file)

    st.success("✅ File loaded successfully!")

    if st.button("🚀 Optimize Resume"):

        keywords = extract_keywords(jd)
        new_resume = optimize(resume_text, keywords)

        st.subheader("📌 Optimized Preview")

        st.markdown(f"""
        <div style="
            background-color:#f4f4f4;
            padding:15px;
            border-radius:10px;
            border:1px solid #ddd;
            height:300px;
            overflow:auto;
        ">
        {new_resume}
        </div>
        """, unsafe_allow_html=True)

        doc = Document()
        doc.add_paragraph(new_resume)
        doc.save("resume.docx")

        with open("resume.docx", "rb") as f:
            st.download_button(
                "⬇️ Download Resume",
                f,
                file_name="optimized_resume.docx"
            )

else:
    st.warning("👈 Please upload resume and paste JD")