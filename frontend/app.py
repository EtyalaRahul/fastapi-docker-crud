import streamlit as st
import requests
import os

API = os.getenv("API_URL", "https://task-backend-latest-tz8c.onrender.com")

st.title("Task Manager")

# CREATE
title = st.text_input("Enter task")

if st.button("Add Task"):
    if title.strip():
        requests.post(
            f"{API}/tasks",
            json={"title": title}
        )
        st.rerun()

# READ
st.subheader("All Tasks")

tasks = requests.get(f"{API}/tasks").json()

for task in tasks:

    col1, col2, col3 = st.columns([4, 1, 1])

    updated_title = col1.text_input(
        "Task",
        value=task["title"],
        key=f"title_{task['id']}",
        label_visibility="collapsed"
    )

    # UPDATE
    if col2.button("Update", key=f"u_{task['id']}"):
        requests.put(
            f"{API}/tasks/{task['id']}",
            json={"title": updated_title}
        )
        st.rerun()

    # DELETE
    if col3.button("Delete", key=f"d_{task['id']}"):
        requests.delete(
            f"{API}/tasks/{task['id']}"
        )
        st.rerun()
