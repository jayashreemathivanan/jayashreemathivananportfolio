
import os
import random
import string
from datetime import datetime

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table,
    TableStyle, Image, PageBreak
)

# PROJECT CONFIGURATION
DATA_FILE = "dataset.csv"
INSTRUCTION_FILE = "instruction.txt"
LOG_FILE = "log.txt"
REPORT_FILE = "report.pdf"

STUDENT_NAME = "Jaya Shree Mathivanan"
STUDENT_EMAIL = "jayashreemathivanan5@gmail.com"
PROFILE_LINK = "https://www.linkedin.com/in/jaya-shree-m"
CERTIFICATION = "https://www.credly.com/users/jayashree-mathivanan.d070514e/edit/badges/credly"

RESULTS = {}

# ------------------------------------------------
# 1. DATA LOADING AND CLEANING
# ------------------------------------------------

def load_data():
    return pd.read_csv(DATA_FILE)

def clean_data():
    df = load_data().copy()
    original_rows = len(df)
    duplicate_count = int(df.duplicated().sum())

    df = df.drop_duplicates().copy()

    for col in ["department", "role"]:
        df[col] = df[col].astype("string").str.strip().str.title()
        df[col] = df[col].replace("", pd.NA)

    for col in ["join_date", "review_date"]:
        df[col] = pd.to_datetime(df[col], errors="coerce")

    numeric_columns = [
        "projects_completed",
        "tasks_completed",
        "hours_worked",
        "quality_score",
        "training_hours"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df.loc[df["projects_completed"] < 0, "projects_completed"] = np.nan
    df.loc[df["tasks_completed"] < 0, "tasks_completed"] = np.nan
    df.loc[df["hours_worked"] <= 0, "hours_worked"] = np.nan
    df.loc[~df["quality_score"].between(0, 100), "quality_score"] = np.nan
    df.loc[df["training_hours"] < 0, "training_hours"] = np.nan

    df.loc[df["review_date"] < df["join_date"], "review_date"] = pd.NaT

    return df, original_rows, duplicate_count

# ------------------------------------------------
# 2. LOGGING
# ------------------------------------------------

def save_log(number, name, result):
    answer = input("Save this operation in log.txt? (yes/no): ").strip().lower()

    if answer in ["yes", "y"]:
        with open(LOG_FILE, "a", encoding="utf-8") as file:
            file.write(
                f"\nDate: {datetime.now()}\n"
                f"Task Number: {number}\n"
                f"Task Name: {name}\n"
                f"Dataset: {DATA_FILE}\n"
                f"Input: Menu option {number}\n"
                f"Output: {str(result)}\n"
                "------------------------------------\n"
            )
        print("Operation saved successfully.")

# ------------------------------------------------
# 3. COMMON TASKS 1-23
# ------------------------------------------------

def task_01():
    s = input("Enter a string: ")
    return (s[0], s[-1]) if s else "Empty string"

def task_02():
    return input("Enter a string: ")[::-1]

def task_03():
    return input("Enter a string: ")[::3]

def task_04():
    s = input("Enter a string: ")
    return s[2:-2] if len(s) >= 4 else "String too short"

def task_05():
    s = input("Enter a string: ")
    if len(s) < 3:
        return "String too short"
    start = (len(s)-3)//2
    return s[start:start+3]

def task_06():
    values = sorted(set(map(float, input("Enter numbers separated by spaces: ").split())))
    return (values[1], values[-2]) if len(values) >= 2 else "Need two distinct numbers"

def task_07():
    return len(input("Enter a string: "))

def task_08():
    values = []
    for i in range(10):
        while True:
            try:
                values.append(float(input(f"Value {i+1}: ")))
                break
            except ValueError:
                print("Enter a valid number.")
    return {"Highest": max(values), "Lowest": min(values)}

def task_09():
    size = int(input("Enter diamond size: "))
    if size <= 0:
        return "Size must be positive"
    lines = []
    for i in list(range(1, size+1)) + list(range(size-1, 0, -1)):
        lines.append(" "*(size-i) + "*"*(2*i-1))
    return "\n".join(lines)

def task_10():
    n = int(input("Enter a number: "))
    return "\n".join(f"{n} x {i} = {n*i}" for i in range(1, 11))

def task_11():
    length = float(input("Length: "))
    width = float(input("Width: "))
    if length < 0 or width < 0:
        return "Negative dimensions not allowed"
    return length * width

def task_12():
    n = int(input("Enter integer: "))
    if n < 2:
        return "Not prime"
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return "Not prime"
    return "Prime"

def task_13():
    a = float(input("First number: "))
    operator = input("Operator (+, -, *, /): ")
    b = float(input("Second number: "))
    if operator == "+":
        return a+b
    elif operator == "-":
        return a-b
    elif operator == "*":
        return a*b
    elif operator == "/" and b != 0:
        return a/b
    return "Invalid operator or division by zero"

def task_14():
    length = int(input("Password length (minimum 4): "))
    if length < 4:
        return "Length must be at least 4"
    characters = string.ascii_letters + string.digits + "!@#$%"
    return "".join(random.choice(characters) for _ in range(length))

def task_15():
    direction = input("C for Celsius to Fahrenheit; F for Fahrenheit to Celsius: ").upper()
    temperature = float(input("Temperature: "))
    if direction == "C":
        return temperature*9/5+32
    elif direction == "F":
        return (temperature-32)*5/9
    return "Invalid conversion"

def task_16():
    words = input("Enter text: ").lower()
    words = words.translate(str.maketrans("", "", string.punctuation)).split()
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts

def task_17():
    return f"{float(input('Enter decimal number: ')):.2f}"

def task_18():
    names = input("Enter names separated by commas: ").split(",")
    ages = input("Enter ages separated by commas: ").split(",")
    if len(names) != len(ages):
        return "Names and ages must match"
    return "\n".join(
        f"{name.strip():20} {int(age.strip())}"
        for name, age in zip(names, ages)
    )

def task_19():
    name = input("Enter name: ").strip()
    if not name:
        return "Name cannot be empty"
    age = float(input("Enter age: "))
    return f"Hello {name}, you are {age:g} years old."

def task_20():
    return f"{int(input('Enter large number: ')):,}"

def task_21():
    date = datetime.strptime(input("Enter date YYYY-MM-DD: "), "%Y-%m-%d")
    return date.strftime("%B %d, %Y")

def task_22():
    n = int(input("Enter number: "))
    result = []
    for i in range(1, 11):
        result.append(f"{n} x {i} = {n*i}")
    return "\n".join(result)

def task_23():
    start = int(input("Start: "))
    end = int(input("End: "))
    divisor = int(input("Divisor: "))
    if divisor == 0 or start > end:
        return "Invalid range or divisor"
    current = start
    while current <= end:
        if current % divisor == 0:
            return current
        current += 1
    return "No divisible number found"

COMMON_TASKS = {
    1: ("Extract first and last characters", task_01),
    2: ("Reverse a string", task_02),
    3: ("Extract every third character", task_03),
    4: ("Remove first two and last two characters", task_04),
    5: ("Middle three characters", task_05),
    6: ("Second lowest and highest", task_06),
    7: ("Find string length", task_07),
    8: ("Highest and lowest of 10 values", task_08),
    9: ("Diamond pattern", task_09),
    10: ("Multiplication table", task_10),
    11: ("Rectangle area", task_11),
    12: ("Prime number check", task_12),
    13: ("Simple calculator", task_13),
    14: ("Random password", task_14),
    15: ("Temperature conversion", task_15),
    16: ("Word frequency counter", task_16),
    17: ("Format float to two decimals", task_17),
    18: ("Names and ages table", task_18),
    19: ("Greeting using f-strings", task_19),
    20: ("Large number formatting", task_20),
    21: ("Date formatting", task_21),
    22: ("Multiplication table using for loop", task_22),
    23: ("First divisible number using while loop", task_23)
}

# ------------------------------------------------
# 4. SET C TASK 24: WORKFORCE AUDIT
# ------------------------------------------------

def task_24():
    original = load_data()
    df, before, duplicates = clean_data()

    result = {
        "Original records": before,
        "Records after duplicate removal": len(df),
        "Duplicates removed": duplicates,
        "Missing values after validation": df.isna().sum().to_dict(),
        "Invalid join dates": int(df["join_date"].isna().sum()),
        "Invalid review dates": int(df["review_date"].isna().sum())
    }

    print(result)
    return result

# ------------------------------------------------
# 5. SET C TASK 25: PRODUCTIVITY
# ------------------------------------------------

def task_25():
    df, _, _ = clean_data()

    df["tasks_per_hour"] = df["tasks_completed"] / df["hours_worked"]
    df["projects_per_100_hours"] = (
        df["projects_completed"] / df["hours_worked"] * 100
    )

    summary = df[
        ["tasks_per_hour", "projects_per_100_hours"]
    ].agg(["mean", "median"]).round(2)

    top_five = df.nlargest(5, "tasks_per_hour")[
        ["employee_id", "tasks_per_hour"]
    ]

    print("Productivity summary:")
    print(summary)
    print("\nTop five employees:")
    print(top_five)

    return {
        "Summary": summary.to_dict(),
        "Top five employees": top_five.to_dict("records")
    }

# ------------------------------------------------
# 6. SET C TASK 26: DEPARTMENT COMPARISON
# ------------------------------------------------

def task_26():
    df, _, _ = clean_data()
    df["tasks_per_hour"] = df["tasks_completed"] / df["hours_worked"]

    summary = df.groupby("department").agg(
        employee_count=("employee_id", "count"),
        average_quality=("quality_score", "mean"),
        average_tasks_per_hour=("tasks_per_hour", "mean"),
        total_projects=("projects_completed", "sum")
    ).round(2)

    print(summary)

    result = {
        "Department summary": summary.to_dict(),
        "Highest quality department": summary["average_quality"].idxmax(),
        "Highest productivity department": summary["average_tasks_per_hour"].idxmax()
    }

    print("\nHighest quality:", result["Highest quality department"])
    print("Highest productivity:", result["Highest productivity department"])

    return result

# ------------------------------------------------
# 7. SET C TASK 27: TRAINING AND QUALITY
# ------------------------------------------------

def task_27():
    df, _, _ = clean_data()

    df["training_group"] = pd.cut(
        df["training_hours"],
        bins=[-np.inf, 5, 15, np.inf],
        labels=["Low", "Moderate", "High"],
        right=False
    )

    summary = df.groupby(
        "training_group", observed=False
    )["quality_score"].mean().round(2)

    print("Average quality by training group:")
    print(summary)

    return {
        "Training group averages": summary.to_dict(),
        "Interpretation": (
            "Training and quality may be associated, but this analysis alone "
            "cannot prove that training caused a quality change. Experience, "
            "role and workload may also influence the result."
        )
    }

# ------------------------------------------------
# 8. SET C TASK 28: DASHBOARD
# ------------------------------------------------

def task_28():
    df, _, _ = clean_data()

    # Department quality bar chart
    quality = df.groupby("department")["quality_score"].mean()

    plt.figure(figsize=(10, 5))
    quality.plot(kind="bar")
    plt.title("Average Quality Score by Department")
    plt.xlabel("Department")
    plt.ylabel("Average Quality Score")
    plt.tight_layout()
    plt.savefig("quality_by_department.png")
    plt.show()
    plt.close()

    # Monthly project line chart
    monthly_df = df.dropna(subset=["review_date"]).copy()
    monthly_df["review_month"] = (
        monthly_df["review_date"].dt.to_period("M").astype(str)
    )
    monthly = monthly_df.groupby("review_month")["projects_completed"].sum()

    plt.figure(figsize=(10, 5))
    monthly.plot(kind="line", marker="o")
    plt.title("Monthly Completed Projects")
    plt.xlabel("Review Month")
    plt.ylabel("Completed Projects")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("monthly_projects.png")
    plt.show()
    plt.close()

    # Training and quality scatter plot
    plt.figure(figsize=(9, 5))
    plt.scatter(df["training_hours"], df["quality_score"], alpha=0.6)
    plt.title("Training Hours versus Quality Score")
    plt.xlabel("Training Hours")
    plt.ylabel("Quality Score")
    plt.tight_layout()
    plt.savefig("training_vs_quality.png")
    plt.show()
    plt.close()

    return "All three dashboard charts generated."

SET_C_TASKS = {
    24: ("Workforce data audit", task_24),
    25: ("Productivity indicators", task_25),
    26: ("Department comparison", task_26),
    27: ("Training and quality profile", task_27),
    28: ("Department dashboard", task_28)
}

# ------------------------------------------------
# 9. PDF REPORT
# ------------------------------------------------

def add_header(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7)
    header = (
        f"{STUDENT_NAME} | {STUDENT_EMAIL} | "
        f"Programming for Data Science | Set C"
    )
    canvas.drawString(35, A4[1]-25, header[:125])
    canvas.drawRightString(A4[0]-35, 20, f"Page {doc.page}")
    canvas.restoreState()

def create_report():
    df, original_count, duplicates = clean_data()
    styles = getSampleStyleSheet()
    story = []

    doc = SimpleDocTemplate(
        REPORT_FILE,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=50,
        bottomMargin=40
    )

    story.append(Paragraph(
        "EMPLOYEE PRODUCTIVITY & WORKFORCE ANALYTICS",
        styles["Title"]
    ))
    story.append(Spacer(1, 15))

    for label, value in [
        ("Student Name", STUDENT_NAME),
        ("Student Email", STUDENT_EMAIL),
        ("Exam Date", datetime.now().strftime("%Y-%m-%d")),
        ("Professional Profile", PROFILE_LINK),
        ("Certification", CERTIFICATION)
    ]:
        story.append(Paragraph(
            f"<b>{label}:</b> {value}",
            styles["BodyText"]
        ))

    story.append(Paragraph("1. Dataset Description", styles["Heading1"]))
    story.append(Paragraph(
        f"The employee dataset contains {original_count} original records "
        f"and {len(df.columns)} columns. It covers employee identity, "
        "department, role, joining date, review date, workload, project "
        "delivery, quality scores and training hours.",
        styles["BodyText"]
    ))

    story.append(Paragraph("2. Data Quality and Cleaning", styles["Heading1"]))
    story.append(Paragraph(
        f"Exact duplicate rows identified: {duplicates}. "
        f"Rows remaining after duplicate removal: {len(df)}. "
        "Text labels were trimmed and standardized. Dates were converted "
        "safely. Invalid dates, negative workload values and scores outside "
        "the valid range were identified and treated as missing. "
        "The original CSV file was not modified.",
        styles["BodyText"]
    ))

    story.append(Paragraph("3. Analytical Results", styles["Heading1"]))

    for number in range(24, 29):
        story.append(Paragraph(
            f"Task {number}: {SET_C_TASKS[number][0]}",
            styles["Heading2"]
        ))

        result = RESULTS.get(number, "Not executed.")
        text_result = str(result).replace(
            "&", "&amp;"
        ).replace("<", "&lt;").replace(">", "&gt;")

        story.append(Paragraph(text_result[:4000], styles["BodyText"]))
        story.append(Spacer(1, 10))

    story.append(PageBreak())
    story.append(Paragraph("4. Dashboard Visualizations", styles["Heading1"]))

    for chart in [
        "quality_by_department.png",
        "monthly_projects.png",
        "training_vs_quality.png"
    ]:
        if os.path.exists(chart):
            story.append(Image(chart, width=450, height=245))
            story.append(Spacer(1, 12))

    story.append(PageBreak())
    story.append(Paragraph("5. Findings and Conclusions", styles["Heading1"]))

    conclusion = """
    This project evaluates employee productivity, workload and performance
    across different departments. Tasks completed per hour and projects
    completed per one hundred working hours provide two measures of
    productivity. Department comparisons show differences in employee
    counts, average quality scores, productivity rates and total project
    delivery. Training exposure is classified into Low, Moderate and High
    groups to compare average quality scores.

    The results can help managers identify departments that may require
    further investigation, workload review or professional development.
    The dashboard provides visual comparisons of quality, monthly project
    delivery and training exposure. These results should be interpreted
    carefully. An association between training hours and quality scores
    does not establish that training caused a quality change. Employee
    experience, role responsibilities, workload and other factors may
    influence performance. Missing values and invalid records may also
    affect the calculated indicators. Further investigation with additional
    workforce information would help managers make more reliable decisions.
    """

    story.append(Paragraph(conclusion, styles["BodyText"]))

    story.append(PageBreak())
    story.append(Paragraph("6. Mini-Project Presentation", styles["Title"]))

    presentation = [
        ("Project Overview",
         "This project analyses employee productivity and workforce "
         "performance. Its objective is to understand workload, quality, "
         "project delivery and training across departments. The intended "
         "stakeholder is a workforce manager."),
        ("Method and Solution",
         "Python and pandas are used to load, validate, clean and analyse "
         "the dataset. The application calculates productivity indicators, "
         "compares departments and groups employees by training exposure."),
        ("Results and Evidence",
         "The analysis includes employee productivity indicators, department "
         "comparisons, average quality by training group and three dashboard "
         "charts. Numerical findings are calculated from the CSV dataset."),
        ("Recommendations and Limitations",
         "Managers can use the results to identify areas for further review "
         "and employee development. The analysis does not establish that "
         "training causes higher quality and is limited by the available data.")
    ]

    for title, description in presentation:
        story.append(Paragraph(title, styles["Heading1"]))
        story.append(Paragraph(description, styles["BodyText"]))
        story.append(Spacer(1, 15))

    story.append(PageBreak())
    story.append(Paragraph(
        "7. Student Professional Profile and Certification",
        styles["Heading1"]
    ))
    story.append(Paragraph(
        f"Student: {STUDENT_NAME}<br/>"
        f"Professional profile: {PROFILE_LINK}<br/>"
        f"Certification: {CERTIFICATION}<br/>"
        "Verification link and presentation video reference: "
        "To be completed.",
        styles["BodyText"]
    ))

    log_text = ""
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, encoding="utf-8") as file:
            log_text = file.read()

    story.append(Paragraph("8. Log Summary", styles["Heading1"]))
    story.append(Paragraph(
        f"Logged operations: {log_text.count('Task Number:')}.",
        styles["BodyText"]
    ))

    story.append(Paragraph("9. Code Appendix", styles["Heading1"]))
    story.append(Paragraph(
        "The complete commented Python source code is submitted separately "
        "as program.py.",
        styles["BodyText"]
    ))

    doc.build(
        story,
        onFirstPage=add_header,
        onLaterPages=add_header
    )

    print("PDF report generated:", REPORT_FILE)

# ------------------------------------------------
# 10. MAIN MENU
# ------------------------------------------------

def main():
    if not os.path.exists(DATA_FILE):
        print("dataset.csv is missing.")
        return

    if not os.path.exists(INSTRUCTION_FILE):
        print("instruction.txt is missing.")
        return

    with open(INSTRUCTION_FILE, encoding="utf-8") as file:
        print(file.read())

    while True:
        print("\n========== EMPLOYEE WORKFORCE ANALYTICS ==========")

        for number, (name, _) in COMMON_TASKS.items():
            print(f"{number}. {name}")

        for number, (name, _) in SET_C_TASKS.items():
            print(f"{number}. {name}")

        print("29. Exit and generate PDF")

        try:
            choice = int(input("Choose a task (1-29): "))

            if choice < 1 or choice > 29:
                print("Enter a number between 1 and 29.")
                continue

            if choice == 29:
                if all(n in RESULTS for n in range(24, 29)):
                    create_report()
                    print("Application completed.")
                    break
                print("Run all five Set C tasks (24-28) before generating the report.")
                continue

            if choice in COMMON_TASKS:
                name, function = COMMON_TASKS[choice]
            else:
                name, function = SET_C_TASKS[choice]

            result = function()
            print("\nRESULT:\n", result)

            if choice >= 24:
                RESULTS[choice] = result

            save_log(choice, name, result)

        except ValueError:
            print("Invalid input. Please enter a valid number.")
        except Exception as error:
            print("An error occurred:", error)

if __name__ == "__main__":
    main()
