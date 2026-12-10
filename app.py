
import streamlit as st
import json
import os

FILE = "students.json"

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Student(Person):
    def __init__(self, sid, name, age, course):
        super().__init__(name, age)
        self.sid = sid
        self.course = course

    def display(self):
        return f"{self.sid} - {self.name} - {self.course}"

def load():
    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as f:
                return [Student(**s) for s in json.load(f)]
        except (json.JSONDecodeError, TypeError, KeyError):
            return []
    return []

def save():
    with open(FILE, "w") as f:
        json.dump([s.__dict__ for s in students], f, indent=4)

students = load()

st.set_page_config(page_title="Student Management System", page_icon="🎓")

st.title("🎓 Student Management System")
st.write("Manage student records easily.")

tab1, tab2, tab3 = st.tabs(["Add Student", "Manage Students", "Search"])

with tab1:
    st.subheader("Add New Student")
    with st.form("add_form"):
        sid = st.text_input("Student ID")
        name = st.text_input("Student Name")
        age = st.number_input("Age", min_value=1, max_value=120, step=1)
        course = st.text_input("Course")

        submitted = st.form_submit_button("Add Student")

        if submitted:
            if not sid.strip() or not name.strip() or not course.strip():
                st.error("Please fill all fields.")
            elif any(s.sid == sid.strip() for s in students):
                st.error("Student ID already exists!")
            else:
                students.append(Student(sid.strip(), name.strip(), int(age), course.strip()))
                save()
                st.success("Student added successfully!")
                st.rerun()

with tab2:
    st.subheader("All Student Records")

    if students:
        for i, student in enumerate(students):
            with st.expander(student.display()):
                st.write(f"**Age:** {student.age}")

                with st.form(f"update_{i}"):
                    new_sid = st.text_input("Student ID", student.sid, key=f"sid_{i}")
                    new_name = st.text_input("Name", student.name, key=f"name_{i}")
                    new_age = st.number_input("Age", min_value=1, max_value=120, value=student.age, key=f"age_{i}")
                    new_course = st.text_input("Course", student.course, key=f"course_{i}")

                    if st.form_submit_button("Update"):
                        if not all(x.strip() for x in [new_sid, new_name, new_course]):
                            st.error("Fill all fields.")
                        elif any(j != i and s.sid == new_sid.strip() for j, s in enumerate(students)):
                            st.error("Student ID already exists!")
                        else:
                            students[i] = Student(new_sid.strip(), new_name.strip(), int(new_age), new_course.strip())
                            save()
                            st.success("Updated!")
                            st.rerun()

                if st.button("Delete Student", key=f"delete_{i}"):
                    students.pop(i)
                    save()
                    st.rerun()
    else:
        st.info("No student records found.")

with tab3:
    st.subheader("Search Students")
    keyword = st.text_input("Search by Student ID or Name")

    if keyword:
        results = [s for s in students if keyword.lower() in s.sid.lower() or keyword.lower() in s.name.lower()]

        if results:
            for s in results:
                st.write(f"**{s.display()}** | Age: {s.age}")
        else:
            st.warning("No matching students found.")

st.divider()
st.caption(f"Total students: {len(students)}")
