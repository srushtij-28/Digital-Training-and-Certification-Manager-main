# Digital Training and Certification Manager

## Project Description

The Digital Training and Certification Manager is a Python-based application designed to manage training programs, participants, course enrollments, attendance, assessments, and certificates.

It helps educational institutions, training centers, and organizations maintain participant records and monitor training progress.

## Features

- Add and manage training courses.
- Register students and employees.
- Enroll participants in training programs.
- Record daily attendance.
- Calculate attendance percentages.
- Record assessment marks.
- Track training completion status.
- Generate unique certificate IDs.
- Maintain certificate records.
- Search participants.
- Generate course-wise reports.
- View training summaries.
- Export participant records to CSV.
- Export enrollment reports to CSV.
- Export certificates to CSV.
- Store application data using JSON.

## Technologies Used

- Python
- JSON
- CSV
- Object-Oriented Programming
- File Handling
- DateTime
- UUID
- Input Validation

## Project Structure

```text
Training_Certification_Manager/
│
├── main.py
├── training_manager.py
├── storage.py
├── validators.py
│
├── data/
│   └── .gitkeep
│
├── exports/
│   └── .gitkeep
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Training_Certification_Manager.git
```

### Step 2: Open the project directory

```bash
cd Training_Certification_Manager
```

### Step 3: Create a virtual environment (optional)

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### Step 5: Run the application

```bash
python main.py
```

No external Python packages are required.

## Application Workflow

1. Create a training course.
2. Register participants.
3. Enroll participants in available courses.
4. Record attendance for each training session.
5. Enter assessment marks.
6. Check attendance and assessment progress.
7. Identify completed and pending enrollments.
8. Generate certificates for eligible participants.
9. View course-wise reports.
10. Export participant, enrollment, and certificate records.

## Example

### Training Course

| Field | Example |
|---|---|
| Course ID | PY101 |
| Course Name | Python Programming |
| Category | Programming |
| Duration | 30 Days |
| Trainer | Rahul Sharma |

### Participant

| Field | Example |
|---|---|
| Participant ID | STU001 |
| Name | Amit Patil |
| Department | Computer Engineering |

### Completion Requirements

- Minimum attendance: 75%.
- Minimum assessment marks: 40 out of 100.
- Attendance must have at least one recorded session.
- Both attendance and assessment requirements must be satisfied before certificate generation.

### Example Result

If a participant attends 8 out of 10 sessions:

Attendance = 80%

If the participant scores 75 marks:

Assessment = 75/100

Training Status = Completed

The application allows a certificate record to be generated.

## Training Status

- **Assessment Pending:** Assessment marks have not been entered.
- **Attendance Pending:** No attendance sessions have been recorded.
- **Attendance Insufficient:** Attendance is below 75%.
- **Assessment Failed:** Assessment marks are below 40.
- **Completed:** Attendance and assessment requirements are satisfied.

## Data Storage

Application records are stored in:

`data/training_data.json`

Generated reports are stored in:

- `exports/participants.csv`
- `exports/enrollments.csv`
- `exports/certificates.csv`

Personal participant records and generated reports are excluded from Git.

## Important Notes

- This is a local training record management application.
- Data is stored using JSON files.
- Certificate generation creates a certificate record and unique certificate ID; it does not generate a printable PDF certificate.
- Attendance is recorded by session date.
- A participant can enroll only once in the same course.
- The completion requirements are configured in the Python application.
- The application does not send emails or notifications automatically.

## Future Improvements

- Add a Tkinter graphical user interface.
- Generate printable PDF certificates.
- Integrate a MySQL database.
- Add administrator and trainer login systems.
- Add QR code-based certificate verification.
- Add email notifications.
- Add course scheduling and batch management.
- Add interactive training dashboards.
- Develop a Django-based web application.

## Learning Outcomes

This project demonstrates:

- Python classes and objects.
- Modular programming.
- JSON data storage.
- CSV report generation.
- CRUD-style record management.
- Attendance tracking.
- Percentage calculations.
- Assessment management.
- UUID generation.
- Input validation.
- Exception handling.
- Searching and filtering.

