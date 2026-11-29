import streamlit as st
import csv
import io
from reportlab.pdfgen import canvas


st.set_page_config(
    page_title="STUDENT REPORT CARD",
    page_icon="🎓",
    layout ="wide"
)

st.sidebar.title("Student Portal")
st.sidebar.write("Welcome to the Student Report Card Generator.")

st.sidebar.divider()

st.sidebar.subheader("Project Information")
st.sidebar.write("Application: Student Report Card")
st.sidebar.write("Technology: Python + Streamlit")
st.sidebar.write("Purpose: Student Performance Analysis")

st.title("STUDENT REPORT GENERATOR")
st.write("Enter The Student Details Below")

def reset_form():
    st.session_state.student_id = ""
    st.session_state.student_name = ""
    st.session_state.python_marks = 0
    st.session_state.sql_marks = 0
    st.session_state.maths_marks = 0
    st.session_state.english_marks = 0
    st.session_state.powerbi_marks = 0
    st.session_state.show_report = False

if "show_report" not in st.session_state:
    st.session_state.show_report = False

st.subheader("Student Details")

col1,col2 =st.columns(2)

with col1:

    student_id =st.text_input("Enter Student ID:", key="student_id")

with col2:

    student_name = st.text_input("Enter Student Name:", key="student_name")


# Subject marks
st.subheader("Enter Subject Marks")

col1, col2 = st.columns(2)

with col1:

    python_marks = st.number_input("Python Marks", min_value=0, max_value=100, step=1,key="python_marks")

    sql_marks = st.number_input("SQL Marks", min_value=0, max_value=100, step=1,key="sql_marks")

    maths_marks = st.number_input("Mathematics Marks", min_value=0, max_value=100, step=1,key="maths_marks")
with col2:

    english_marks = st.number_input("English Marks", min_value=0, max_value=100, step=1,key="english_marks")

    powerbi_marks = st.number_input("Power BI Marks", min_value=0, max_value=100, step=1,key="powerbi_marks")

if st.button("Generate report card"):
    if student_id.strip() == "" or student_name.strip() == "":
        st.warning("Please enter Student ID and Student Name.")

    else:
        st.session_state.show_report = True
        

st.divider()

if st.session_state.show_report:

        st.subheader("Student Report Card")

        st.write("Student ID:", student_id)
        st.write("Student Name:", student_name)

        st.write("Python:", python_marks)
        st.write("SQL:", sql_marks)
        st.write("Mathematics:", maths_marks)
        st.write("English:", english_marks)
        st.write("Power BI:", powerbi_marks)

        st.subheader("subject-wise performance")
        marks_data = {
            "subjects" :["Python", "SQL", "Mathematics", "English", "Power BI"],
            "marks" : [
                    python_marks,
                    sql_marks,
                    maths_marks,
                    english_marks,
                    powerbi_marks
            ]
        
        }

        st.table(marks_data)


        # Calculate total
        total = (
            python_marks + sql_marks + maths_marks
            + english_marks + powerbi_marks
        )

        # Calculate average
        average = total / 5

        # Calculate grade
        if average >= 90:
            grade = "A"
        elif average >= 80:
            grade = "B"
        elif average >= 70:
            grade = "C"
        elif average >= 60:
            grade = "D"
        else:
            grade = "F"

        # Calculate result
        if average >= 40:
            result = "PASS"
        else:
            result = "FAIL"
        

        output = io.StringIO()

        writer = csv.writer(output)

        writer.writerow(["STUDENT REPORT CARD"])
        writer.writerow([])

        # Student details
        writer.writerow(["Student ID", student_id])
        writer.writerow(["Student Name", student_name])
        writer.writerow([])

        # Subject marks heading
        writer.writerow(["Subject", "Marks"])

        # Subject marks
        writer.writerow(["Python", python_marks])
        writer.writerow(["SQL", sql_marks])
        writer.writerow(["Mathematics", maths_marks])
        writer.writerow(["English", english_marks])
        writer.writerow(["Power BI", powerbi_marks])

        writer.writerow([])

        # Academic performance
        writer.writerow(["Total Marks", total])
        writer.writerow(["Average", average])
        writer.writerow(["Grade", grade])
        writer.writerow(["Result", result])



        st.download_button(
            label="Download Report Card",
            data=output.getvalue(),
            file_name="student_report.csv",
            mime="text/csv"
        )
        st.info("Your student report is ready to download.")
        pdf_output = io.BytesIO()
        pdf = canvas.Canvas(pdf_output)

        # Set page background and border
        pdf.setStrokeColorRGB(0.1, 0.2, 0.5)
        pdf.setLineWidth(2)
        pdf.rect(30, 30, 552, 732)

        # Add report title
        pdf.setFillColorRGB(0.1, 0.2, 0.5)
        pdf.setFont("Helvetica-Bold", 22)
        pdf.drawCentredString(306, 730, "STUDENT REPORT CARD")

        # Add a line below the title
        pdf.setStrokeColorRGB(0.2, 0.4, 0.7)
        pdf.setLineWidth(2)
        pdf.line(70, 700, 542, 700)

        # Reset text color to black
        pdf.setFillColorRGB(0, 0, 0)
        pdf.setFont("Helvetica", 12)  

        pdf.drawString(70,670,f"student ID:{student_id}")
        pdf.drawString(70,645, f"Student Name: {student_name}")


    # Subject-wise marks
       
        pdf.setFillColorRGB(0.1, 0.2, 0.5)
        pdf.setFont("Helvetica-Bold", 16)
        pdf.drawString(50, 600, "Subject-wise Performance")

        # Table headings
        pdf.setFillColorRGB(0.85, 0.9, 1)
        pdf.rect(50, 555, 480, 30, fill=1,stroke=0)

        pdf.setFillColorRGB(0, 0, 0)
        pdf.setFont("Helvetica-Bold", 12)

        pdf.drawString(70, 565, "Subject")
        pdf.drawString(400, 565, "Marks")

        # Subject data
        subjects = [
            ("Python", python_marks),
            ("SQL", sql_marks),
            ("Mathematics", maths_marks),
            ("English", english_marks),
            ("Power BI", powerbi_marks)
        ]

        pdf.setFont("Helvetica", 12)

        y = 535

        for subject, marks in subjects:
            pdf.drawString(70, y, subject)
            pdf.drawString(400, y, str(marks))

            pdf.line(50, y - 10, 530, y - 10)

            y -= 35

        # Academic performance
        
        pdf.setFillColorRGB(0.1, 0.2, 0.5)
        pdf.setFont("Helvetica-Bold", 16)
        pdf.drawString(50, 330, "Academic Performance")

        # Background for results
        pdf.setFillColorRGB(0.9, 0.94, 1)
        pdf.roundRect(50, 170, 480, 130, 10, fill=1, stroke=0)

        # Display results
        pdf.setFillColorRGB(0, 0, 0)
        pdf.setFont("Helvetica-Bold", 12)

        pdf.drawString(70, 270, f"Total Marks: {total}")
        pdf.drawString(70, 240, f"Average: {average:.2f}")
        pdf.drawString(70, 210, f"Grade: {grade}")

        # Highlight PASS or FAIL
        if result == "PASS":
            pdf.setFillColorRGB(0, 0.5, 0)
        else:
            pdf.setFillColorRGB(0.8, 0, 0)

        pdf.drawString(70, 180, f"Result: {result}")

        pdf.save()
        pdf_output.seek(0)

        st.download_button(
            label="Download PDF Report Card",
            data = pdf_output.getvalue(),
            file_name="student_report.pdf",
            mime="application/pdf"
        )



        # Display results
        st.subheader("Academic Performance")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Total Marks", total)
            st.metric("Grade", grade)

        with col2:
            st.metric("Average", f"{average:.2f}")
            st.metric("Result", result)

        if result == "PASS":
            st.success("Congratulations! Student Passed.")
        else:
            st.error("Student Failed. Better luck next time!")

st.button("Clear Form", on_click=reset_form)