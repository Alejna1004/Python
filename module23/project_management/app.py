import streamlit as st
import requests
import pandas as pd

st.title("Project Management App")

st.header("Add a Developer")
dev_name= st.text_input("Developer Name")
dev_experience = st.number_input("Experience(Years)", min_value=0, max_value=50, value=0)

if st.button("Create Developer"):
    dev_data = {"name": dev_name, "experience": dev_experience}
    response = requests.post("http://localhost:8000/project", json=dev_data)

st.header("Add Project")
project_title = st.text_input("Project Title")
project_description = st.text_area("Project Description")
project_langs = st.text_input("Languages used (comma-separated)")
lead_dev_name = st.text_input("Lead Developer Name")
lead_dev_experience = st.number_input("Lead Developer Experience(Years)", min_value=0, max_value=50, value=0)

if st.button("Create Project"):
    lead_dev_data = {'name': lead_dev_name, 'experience': lead_dev_experience}
    project_data = {
        "title": project_title,
        "description": project_description,
        "languages": project_langs,
        "lead_developer": lead_dev_data
    }
    response = requests.post("http://localhost:8000/project", json=project_data)
    st.json(response.json())

    st.header("Project Dashboard")

    if st.button("Get Projects"):
        response = requests.get("http://localhost:8000/projects/")
        project_data = response.json()['projects']

        if project_data:
            project_df = pd.DataFrame(project_data)

            st.subheader("Projects Overview")
            st.dataframe(project_df)

            st.subheader("Project Details")
            for project in project_data:
                st.markdown(f"**Title**{project['title']}")
                st.markdown(f"**Description**{project['description']}")
                st.markdown(f"**Lead Developer**{project['lead_developer']['name']}with"
                            f"{project['lead_developer']['experience']} years of experience"
                )
                st.markdown("---")
        elif project_data is not None:
            st.warning("No projects found.")
