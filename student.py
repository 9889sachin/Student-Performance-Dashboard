# student_dashboard_fixed.py

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# 1. Load and Display Dataset
# -----------------------------
st.title("🎓 Student Performance Dashboard")

# Load dataset
df = pd.read_csv("students_data.csv")

# Rename columns (optional) for easier access
df.rename(columns={"Attendance (%)": "Attendance"}, inplace=True)

# Display data
st.header("📘 Full Dataset")
st.dataframe(df)

# -----------------------------
# 2. Sidebar Filters
# -----------------------------
st.sidebar.header("🔍 Filters")

# Filter by Course
course_list = ["All"] + sorted(df["Course"].unique().tolist())
selected_course = st.sidebar.selectbox("Select Course", course_list)

# Filter by City
city_list = df["City"].unique().tolist()
selected_cities = st.sidebar.multiselect("Select City", city_list, default=city_list)

# Filter by Minimum Marks
min_marks = st.sidebar.slider("Minimum Marks", 0, 100, 0)

# Filter by Gender
gender_option = st.sidebar.radio("Select Gender", ("All", "Male", "Female"))

# Apply filters
filtered_df = df.copy()

if selected_course != "All":
    filtered_df = filtered_df[filtered_df["Course"] == selected_course]

filtered_df = filtered_df[filtered_df["City"].isin(selected_cities)]
filtered_df = filtered_df[filtered_df["Marks"] >= min_marks]

if gender_option != "All":
    filtered_df = filtered_df[filtered_df["Gender"] == gender_option]

st.header("🎯 Filtered Data")
st.dataframe(filtered_df)

# -----------------------------
# 3. Display Key Metrics
# -----------------------------
st.header("📊 Summary Statistics")

if not filtered_df.empty:
    avg_marks = round(filtered_df["Marks"].mean(), 2)
    avg_attendance = round(filtered_df["Attendance"].mean(), 2)
    total_students = filtered_df.shape[0]

    col1, col2, col3 = st.columns(3)
    col1.metric("Average Marks", avg_marks)
    col2.metric("Average Attendance", f"{avg_attendance}%")
    col3.metric("Total Students", total_students)

    # Performance Message
    if avg_marks > 85:
        st.success("🌟 Excellent performance!")
    elif avg_marks >= 70:
        st.info("👍 Good performance.")
    else:
        st.warning("⚠️ Needs improvement.")
else:
    st.error("No data available after applying filters!")

# -----------------------------
# 4. Text Input Search
# -----------------------------
st.header("🔎 Search Student by Name")
search_name = st.text_input("Enter student name:")

if search_name:
    search_result = df[df["Name"].str.contains(search_name, case=False, na=False)]
    if not search_result.empty:
        st.write(search_result)
    else:
        st.error("No student found with that name.")

# -----------------------------
# 5. Buttons
# -----------------------------
st.header("🏅 Quick Actions")

col1, col2 = st.columns(2)
if col1.button("Show Top Performers"):
    top_students = df[df["Marks"] > 90]
    st.write("### 🥇 Top Performers (Marks > 90)")
    st.dataframe(top_students)

if col2.button("Show All Data"):
    st.write("### 📘 All Students Data")
    st.dataframe(df)

# -----------------------------
# 6. Charts
# -----------------------------
st.header("📈 Charts and Visualizations")

# Bar Chart - Marks by Name
st.subheader("Marks by Student")
st.bar_chart(filtered_df.set_index("Name")["Marks"])

# Line Chart - Attendance (renamed column)
if "Attendance" in filtered_df.columns:
    st.subheader("Attendance Trend")
    st.line_chart(filtered_df.set_index("Name")["Attendance"])

# Optional matplotlib chart
fig, ax = plt.subplots()
ax.hist(filtered_df["Marks"], bins=10)
ax.set_title("Marks Distribution")
ax.set_xlabel("Marks")
ax.set_ylabel("Number of Students")
st.pyplot(fig)

# -----------------------------
# 7. Image Banner
# -----------------------------
# st.header("🖼️ Dashboard Banner")
# st.image("streamlit.png", caption="Powered by Streamlit", use_container_width=True)
