import streamlit as st

from resume_tailor import (tailor_resume)

from resume_parser import (extract_resume_text)

from analyzer import (extract_skills, compare_skills)

from ai_analyzer import (analyze_resume)

from job_ranker import (rank_jobs)

from pdf_exporter import (export_pdf)

from cover_letter_generator import (generate_cover_letter)

st.title("AI Resume Analyzer")

resume_file = st.file_uploader("Upload Resume", type=["pdf"])

job1 = st.text_area("Job Description #1")
job2 = st.text_area("Job Description #2")
job3 = st.text_area("Job Description #3")

if st.button("Analyze"):

    if resume_file is None:
        st.error("Please upload a resume.")
        st.stop()

    if not any([
        job1.strip(),
        job2.strip(),
        job3.strip()
    ]):

        st.error(
            "Please enter at least one job description."
        )

        st.stop()

    resume_text = extract_resume_text(resume_file)

    jobs = [("Job 1", job1), ("Job 2", job2), ("Job 3", job3)]
    rankings = rank_jobs(resume_text, jobs)

    st.subheader("Job Rankings")
    for title, score, _ in rankings:
        st.write(f"{title}: {score}%")

    best_job = rankings[0]
    best_title = best_job[0]
    best_score = best_job[1]
    best_description = best_job[2]

    st.success(f"Best Match: {best_title}")

    from vector_store import (store_resume, search_resume)

    from semantic_match import (calculate_similarity)

    store_resume(resume_text)

    semantic_score = calculate_similarity(resume_text, best_description)

    relevant_sections = search_resume(best_description)

    st.subheader("Most Relevant Resume Sections")

    for i, section in enumerate(relevant_sections, start=1):
        st.markdown(f"**Section {i}**")
        st.write(section)
    
    resume_skills = extract_skills(resume_text)

    job_skills = extract_skills(best_description)

    score, matched, missing = (compare_skills(resume_skills, job_skills))

    st.subheader("Matched Skills")

    if matched:
        for skill in matched:
            st.write(f"✅ {skill}")
    else:
        st.write("No matching skills found.")

    st.subheader("Missing Skills")

    if missing:
        for skill in missing:
            st.write(f"❌ {skill}")
    else:
        st.write("No missing skills found.")


    col1, col2 = st.columns(2)

    with col1:
        st.metric("Semantic Match Score", f"{semantic_score}%")
        st.progress(min(int(semantic_score), 100))

    with col2:
        st.metric("Keyword Match Score", f"{score:.0f}%")    

    if st.button("Generate Tailored Resume"):
        tailored_resume = tailor_resume(resume_text, best_description)
        st.subheader("Tailored Resume")
        st.markdown(tailored_resume)
        resume_pdf = export_pdf(tailored_resume, "tailored_resume.pdf")
        with open(resume_pdf, "rb") as file:
            st.download_button(
                label="Download Tailored Resume",
                data=file,
                file_name="tailored_resume.pdf",
                mime="application/pdf"
        )

    analysis = analyze_resume("\n".join(relevant_sections), best_description)
    st.markdown(analysis)

if st.button(
    "Generate Cover Letter"
):

    cover_letter = (
        generate_cover_letter(
            resume_text,
            best_description
        )
    )

    st.subheader(
        "Cover Letter"
    )

    st.markdown(
        cover_letter
    )

    cover_pdf = export_pdf(
        cover_letter,
        "cover_letter.pdf"
    )

    with open(
        cover_pdf,
        "rb"
    ) as file:

        st.download_button(
            label="Download Cover Letter",
            data=file,
            file_name="cover_letter.pdf",
            mime="application/pdf"
        )