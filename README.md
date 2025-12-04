📘 GradeBook Analyzer
A Python mini-project for analysing and reporting student grades.

🎯 Project Overview
The GradeBook Analyzer is a command-line Python tool that allows users to:
Enter student names and marks manually or import them from a CSV file.
Perform key statistical analysis (average, median, min, max).
Assign letter grades automatically.
Filter pass/fail students.
Display a formatted results table.
Repeat analysis using a simple CLI menu.

🗂️ Features
✔ Manual data entry
✔ CSV file import
✔ Statistical functions (mean, median, min, max)
✔ Automatic grade assignment (A–F)
✔ Pass/Fail filter using list comprehensions
✔ Formatted output table
✔ Loop-based menu for repeated analysis
✔ Modular functions & clean code

📁 Project Structure
gradebook_analyzer/
│── gradebook.py
│── sample.csv   (optional)
│── README.md

🛠️ How to Run the Program
Clone the repository:
git clone <https://github.com/harshitkumar378/Assignment.2-python.git>
Navigate to the folder:
cd gradebook_analyzer
Run the program:
python gradebook.py

📊 Input Options
You can choose from two input methods:
1️⃣ Manual Entry
Enter student names and marks one by one.
2️⃣ CSV Import
Provide a CSV with the format:
Name,Marks
Alice,78
Bob,92

🧮 Statistical Outputs
The script calculates:
Average Score
Median Score
Highest Score
Lowest Score

🏷️ Grade Boundaries
Score Range	Grade
90–100	A
80–89	B
70–79	C
60–69	D
Below 60	F
✔ Pass/Fail System
Pass: score ≥ 40
Fail: score < 40
Displayed using list comprehensions.

📄 Example Output
Name    Marks   Grade
-------------------------
Alice   78      C
Bob     92      A

🔁 Menu System
After finishing the analysis, you can:
Run again
Exit the program

📌 Submission Checklist (for project requirement)
 gradebook.py with full CLI
 All 6 tasks completed
 Manual testing with 5+ students
 CSV file tested
 Modular functions + comments

👨‍💻 Author
Harshit Kumar

THANK YOU !!
