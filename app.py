import pandas as pd
import streamlit as st

from Modules.pdf_reader import read_uploaded_resumes
from Modules.preprocess import preprocess_text
from Modules.ranking import rank_candidates
from Modules.skill_extractor import extract_skills
from Modules.candidate_summary import generate_summary


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Resume Screening Tool",
    page_icon="📄",
    layout="wide"
)


# ---------------- HEADER ----------------

st.markdown(
    """
    <h1 style='text-align:center;'>
    📄 AI Resume Screening & Candidate Ranking Tool
    </h1>
    """,
    unsafe_allow_html=True
)


st.markdown(
    """
    <p style='text-align:center; font-size:18px;'>
    An AI-powered recruitment assistant that analyzes resumes,
    matches candidates with job requirements, and ranks the
    best-fit candidates using NLP and Machine Learning.
    </p>
    """,
    unsafe_allow_html=True
)


st.markdown(
    """
    <p style='text-align:center;'>
    🤖 NLP &nbsp; | &nbsp;
    📊 TF-IDF &nbsp; | &nbsp;
    🔍 Cosine Similarity &nbsp; | &nbsp;
    🐍 Python
    </p>
    """,
    unsafe_allow_html=True
)


# ---------------- SIDEBAR ----------------


st.sidebar.markdown(
    """
    ## 👔 Recruiter Workspace

    Upload candidate resumes and job
    requirements to start AI screening.
    """
)


st.sidebar.divider()


uploaded_resumes = st.sidebar.file_uploader(
    "📂 Upload Candidate Resumes",
    type=["pdf"],
    accept_multiple_files=True
)


uploaded_job = st.sidebar.file_uploader(
    "📄 Upload Job Description",
    type=["txt"]
)


st.sidebar.divider()


analyze = st.sidebar.button(
    "🚀 Start AI Screening",
    use_container_width=True
)



# ---------------- ANALYSIS ----------------


if analyze:


    if not uploaded_resumes:

        st.warning(
            "Please upload candidate resumes."
        )

        st.stop()



    if not uploaded_job:

        st.warning(
            "Please upload job description."
        )

        st.stop()



    st.success(
        "✅ Candidate Analysis Completed"
    )


    # Read Job Description

    job_text = uploaded_job.read().decode(
        "utf-8"
    )


    job_description = preprocess_text(
        job_text
    )



    # Read Resumes

    raw_resumes = read_uploaded_resumes(
        uploaded_resumes
    )



    processed_resumes = {}


    for filename, text in raw_resumes.items():

        processed_resumes[filename] = preprocess_text(
            text
        )



    # Ranking

    results = rank_candidates(
        job_description,
        processed_resumes
    )



    # Skill Matching

    job_skills = extract_skills(
        job_description
    )


    candidate_skills = {}


    for filename, resume in processed_resumes.items():

        resume_skills = extract_skills(
            resume
        )


        matched = list(
            set(job_skills)
            &
            set(resume_skills)
        )


        missing = list(
            set(job_skills)
            -
            set(resume_skills)
        )


        candidate_skills[filename] = {

            "Matched":
            ", ".join(matched)
            if matched else "None",

            "Missing":
            ", ".join(missing)
            if missing else "None"
        }



    df = pd.DataFrame(results)



    df["Matched Skills"] = df["Candidate"].apply(
        lambda x:
        candidate_skills[x]["Matched"]
    )


    df["Missing Skills"] = df["Candidate"].apply(
        lambda x:
        candidate_skills[x]["Missing"]
    )



    # ---------------- DASHBOARD ----------------


    st.subheader(
        "📊 Recruitment Dashboard"
    )


    c1,c2,c3,c4 = st.columns(4)


    c1.metric(
        "📄 Candidates",
        len(df)
    )


    c2.metric(
        "🏆 Top Score",
        f"{df.Score.max()}%"
    )


    c3.metric(
        "🥇 Best Candidate",
        df.loc[
            df.Score.idxmax(),
            "Candidate"
        ]
    )


    c4.metric(
        "⭐ Shortlisted",
        len(
            df[df.Score >= 40]
        )
    )



    # ---------------- TABS ----------------


    tab1, tab2, tab3 = st.tabs(
        [
            "🏆 Ranking",
            "👤 Candidate Profiles",
            "📥 Reports"
        ]
    )



    # Ranking

    with tab1:


        st.subheader(
            "🏆 Candidate Ranking"
        )


        for index,row in df.iterrows():


            score = row["Score"]


            if score >= 70:

                status = "🟢 Strong Match"

            elif score >= 40:

                status = "🟡 Review Candidate"

            else:

                status = "🔴 Low Match"



            st.markdown(
                f"""
                ### #{index+1} 👤 {row['Candidate']}

                **Match Score:** {score}%

                **Status:** {status}

                ✅ **Matched Skills:**  
                {row['Matched Skills']}

                ❌ **Missing Skills:**  
                {row['Missing Skills']}

                ---
                """
            )



        st.subheader(
            "📈 Candidate Score Comparison"
        )


        st.bar_chart(
            df.set_index(
                "Candidate"
            )["Score"]
        )



    # Profiles

    with tab2:


        st.subheader(
            "🤖 AI Candidate Summary"
        )


        for _,row in df.iterrows():


            with st.expander(
                row["Candidate"]
            ):


                summary = generate_summary(
                    row["Candidate"],
                    row["Score"],
                    row["Matched Skills"],
                    row["Missing Skills"]
                )


                st.info(summary)



    # Reports

    with tab3:


        st.subheader(
            "⬇ Download Report"
        )


        csv = df.to_csv(
            index=False
        ).encode(
            "utf-8"
        )


        st.download_button(
            "Download CSV Report",
            csv,
            "candidate_ranking.csv",
            "text/csv"
        )