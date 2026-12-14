from training_manager import TrainingManager

manager = TrainingManager()


def line():
    print("-" * 65)


def show_menu():
    line()
    print("       DIGITAL TRAINING AND CERTIFICATION MANAGER")
    line()
    print("1.  Add Training Course")
    print("2.  Register Participant")
    print("3.  View All Courses")
    print("4.  View All Participants")
    print("5.  Enroll Participant")
    print("6.  View Enrollments")
    print("7.  Record Attendance")
    print("8.  Record Assessment Marks")
    print("9.  View Enrollment Progress")
    print("10. Generate Certificate")
    print("11. View Certificates")
    print("12. Search Participants")
    print("13. Course-wise Report")
    print("14. Training Summary")
    print("15. Export Participants")
    print("16. Export Enrollments")
    print("17. Export Certificates")
    print("0.  Exit")
    line()


def add_course():
    print("\nADD TRAINING COURSE")

    course = manager.add_course(
        input("Course ID: "),
        input("Course Name: "),
        input("Category: "),
        input("Duration (days): "),
        input("Trainer Name: ")
    )

    print(f"\nCourse '{course['name']}' added successfully.")


def register_participant():
    print("\nREGISTER PARTICIPANT")

    participant = manager.register_participant(
        input("Participant ID: "),
        input("Participant Name: "),
        input("Email: "),
        input("Department: ")
    )

    print(f"\nParticipant '{participant['name']}' registered successfully.")


def view_courses():
    print("\nTRAINING COURSES")
    line()

    if not manager.data["courses"]:
        print("No courses available.")
        return

    for course in manager.data["courses"]:
        print(f"Course ID: {course['course_id']}")
        print(f"Course Name: {course['name']}")
        print(f"Category: {course['category']}")
        print(f"Duration: {course['duration']} days")
        print(f"Trainer: {course['trainer']}")
        line()


def view_participants():
    print("\nREGISTERED PARTICIPANTS")
    line()

    if not manager.data["participants"]:
        print("No participants registered.")
        return

    for person in manager.data["participants"]:
        print(f"Participant ID: {person['participant_id']}")
        print(f"Name: {person['name']}")
        print(f"Email: {person['email']}")
        print(f"Department: {person['department']}")
        line()


def enroll_participant():
    print("\nENROLL PARTICIPANT")

    enrollment = manager.enroll_participant(
        input("Participant ID: "),
        input("Course ID: "),
        input("Course Start Date (YYYY-MM-DD): ")
    )

    print("\nEnrollment successful.")
    print(f"Enrollment ID: {enrollment['enrollment_id']}")


def view_enrollments():
    print("\nCOURSE ENROLLMENTS")
    line()

    if not manager.data["enrollments"]:
        print("No enrollments available.")
        return

    for enrollment in manager.data["enrollments"]:
        print(f"Enrollment ID: {enrollment['enrollment_id']}")
        print(f"Participant: {enrollment['participant_name']}")
        print(f"Course: {enrollment['course_name']}")
        print(f"Start Date: {enrollment['start_date']}")
        print(f"Status: {manager.get_enrollment_status(enrollment)}")
        line()


def record_attendance():
    print("\nRECORD ATTENDANCE")

    enrollment_id = input("Enrollment ID: ")
    session_date = input("Session Date (YYYY-MM-DD): ")

    print("1. Present")
    print("2. Absent")

    choice = input("Select attendance status: ").strip()

    statuses = {
        "1": "Present",
        "2": "Absent"
    }

    if choice not in statuses:
        raise ValueError("Invalid attendance choice.")

    manager.record_attendance(
        enrollment_id,
        session_date,
        statuses[choice]
    )

    print("Attendance recorded successfully.")


def record_assessment():
    print("\nRECORD ASSESSMENT")

    enrollment = manager.record_assessment(
        input("Enrollment ID: "),
        input("Assessment Marks (0-100): "),
        input("Assessment Date (YYYY-MM-DD): ")
    )

    print("\nAssessment recorded successfully.")
    print(f"Participant: {enrollment['participant_name']}")
    print(f"Marks: {enrollment['assessment_marks']}")


def view_progress():
    enrollment_id = input("Enter Enrollment ID: ")
    enrollment = manager.get_enrollment(enrollment_id)

    if not enrollment:
        raise ValueError("Enrollment not found.")

    attendance = manager.attendance_summary(enrollment)

    print("\nTRAINING PROGRESS")
    line()

    print(f"Enrollment ID: {enrollment['enrollment_id']}")
    print(f"Participant: {enrollment['participant_name']}")
    print(f"Course: {enrollment['course_name']}")
    print(f"Total Sessions: {attendance['total_sessions']}")
    print(f"Present: {attendance['present']}")
    print(f"Absent: {attendance['absent']}")
    print(f"Attendance: {attendance['percentage']}%")

    marks = enrollment["assessment_marks"]

    print(
        f"Assessment Marks: {marks if marks is not None else 'Not Recorded'}"
    )

    print(f"Training Status: {manager.get_enrollment_status(enrollment)}")
    line()


def generate_certificate():
    print("\nGENERATE CERTIFICATE")

    certificate = manager.generate_certificate(
        input("Enrollment ID: ")
    )

    print("\nCertificate generated successfully!")
    print(f"Certificate ID: {certificate['certificate_id']}")
    print(f"Participant: {certificate['participant_name']}")
    print(f"Course: {certificate['course_name']}")
    print(f"Issue Date: {certificate['issue_date']}")


def view_certificates():
    print("\nGENERATED CERTIFICATES")
    line()

    if not manager.data["certificates"]:
        print("No certificates generated.")
        return

    for certificate in manager.data["certificates"]:
        print(f"Certificate ID: {certificate['certificate_id']}")
        print(f"Participant: {certificate['participant_name']}")
        print(f"Course: {certificate['course_name']}")
        print(f"Assessment Marks: {certificate['assessment_marks']}")
        print(
            f"Attendance: {certificate['attendance_percentage']}%"
        )
        print(f"Issue Date: {certificate['issue_date']}")
        line()


def search_participants():
    keyword = input("Enter participant ID, name, email or department: ")

    results = manager.search_participants(keyword)

    print("\nSEARCH RESULTS")
    line()

    if not results:
        print("No matching participants found.")
        return

    for person in results:
        print(f"ID: {person['participant_id']}")
        print(f"Name: {person['name']}")
        print(f"Email: {person['email']}")
        print(f"Department: {person['department']}")
        line()


def course_report():
    course_id = input("Enter Course ID: ")
    course = manager.get_course(course_id)

    if not course:
        raise ValueError("Course not found.")

    enrollments = manager.get_course_enrollments(course_id)

    print(f"\nREPORT: {course['name']}")
    line()

    print(f"Course ID: {course['course_id']}")
    print(f"Trainer: {course['trainer']}")
    print(f"Duration: {course['duration']} days")
    print(f"Total Enrollments: {len(enrollments)}")

    completed = sum(
        1 for enrollment in enrollments
        if manager.get_enrollment_status(enrollment) == "Completed"
    )

    print(f"Completed: {completed}")
    print(f"Pending/In Progress: {len(enrollments) - completed}")

    line()

    for enrollment in enrollments:
        attendance = manager.attendance_summary(enrollment)

        print(f"Participant: {enrollment['participant_name']}")
        print(f"Enrollment ID: {enrollment['enrollment_id']}")
        print(f"Attendance: {attendance['percentage']}%")
        print(f"Status: {manager.get_enrollment_status(enrollment)}")
        line()


def training_summary():
    summary = manager.get_summary()

    print("\nTRAINING SUMMARY")
    line()

    print(f"Total Courses: {summary['total_courses']}")
    print(f"Total Participants: {summary['total_participants']}")
    print(f"Total Enrollments: {summary['total_enrollments']}")
    print(f"Completed Enrollments: {summary['completed']}")
    print(f"In Progress/Pending: {summary['in_progress']}")
    print(f"Certificates Generated: {summary['certificates']}")

    line()


def export_participants():
    path = manager.export_participants()
    print(f"Participants exported successfully: {path}")


def export_enrollments():
    path = manager.export_enrollments()
    print(f"Enrollments exported successfully: {path}")


def export_certificates():
    path = manager.export_certificates()
    print(f"Certificates exported successfully: {path}")


def main():
    actions = {
        "1": add_course,
        "2": register_participant,
        "3": view_courses,
        "4": view_participants,
        "5": enroll_participant,
        "6": view_enrollments,
        "7": record_attendance,
        "8": record_assessment,
        "9": view_progress,
        "10": generate_certificate,
        "11": view_certificates,
        "12": search_participants,
        "13": course_report,
        "14": training_summary,
        "15": export_participants,
        "16": export_enrollments,
        "17": export_certificates
    }

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "0":
            print("\nThank you for using Training and Certification Manager!")
            break

        action = actions.get(choice)

        if action:
            try:
                action()
            except ValueError as error:
                print(f"\nError: {error}")
            except OSError as error:
                print(f"\nFile operation error: {error}")
        else:
            print("\nInvalid choice. Please try again.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
