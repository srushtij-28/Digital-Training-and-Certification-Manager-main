import csv
from pathlib import Path
from uuid import uuid4
from datetime import date

from storage import Storage
from validators import (
    required_text,
    positive_int,
    valid_date,
    valid_marks
)


class TrainingManager:
    PASSING_MARKS = 40
    MINIMUM_ATTENDANCE = 75

    def __init__(self):
        self.storage = Storage()
        self.data = self.storage.load()

    def save(self):
        self.storage.save(self.data)

    def get_course(self, course_id):
        course_id = course_id.strip().upper()

        return next(
            (
                course for course in self.data["courses"]
                if course["course_id"] == course_id
            ),
            None
        )

    def get_participant(self, participant_id):
        participant_id = participant_id.strip().upper()

        return next(
            (
                person for person in self.data["participants"]
                if person["participant_id"] == participant_id
            ),
            None
        )

    def get_enrollment(self, enrollment_id):
        enrollment_id = enrollment_id.strip().upper()

        return next(
            (
                enrollment for enrollment in self.data["enrollments"]
                if enrollment["enrollment_id"] == enrollment_id
            ),
            None
        )

    def add_course(self, course_id, name, category, duration, trainer):
        course_id = required_text(course_id, "Course ID").upper()

        if self.get_course(course_id):
            raise ValueError("Course ID already exists.")

        course = {
            "course_id": course_id,
            "name": required_text(name, "Course name"),
            "category": required_text(category, "Category"),
            "duration": positive_int(duration, "Duration"),
            "trainer": required_text(trainer, "Trainer"),
            "created_at": date.today().isoformat()
        }

        self.data["courses"].append(course)
        self.save()

        return course

    def register_participant(self, participant_id, name, email, department):
        participant_id = required_text(
            participant_id, "Participant ID"
        ).upper()

        if self.get_participant(participant_id):
            raise ValueError("Participant ID already exists.")

        participant = {
            "participant_id": participant_id,
            "name": required_text(name, "Participant name"),
            "email": required_text(email, "Email"),
            "department": required_text(department, "Department"),
            "registered_at": date.today().isoformat()
        }

        self.data["participants"].append(participant)
        self.save()

        return participant

    def enroll_participant(self, participant_id, course_id, start_date):
        participant = self.get_participant(participant_id)
        course = self.get_course(course_id)

        if not participant:
            raise ValueError("Participant not found.")

        if not course:
            raise ValueError("Course not found.")

        start_date = valid_date(start_date, "Start date")

        if date.fromisoformat(start_date) < date.today():
            raise ValueError("Start date cannot be in the past.")

        existing = any(
            enrollment["participant_id"] == participant["participant_id"]
            and enrollment["course_id"] == course["course_id"]
            for enrollment in self.data["enrollments"]
        )

        if existing:
            raise ValueError("Participant is already enrolled in this course.")

        enrollment = {
            "enrollment_id": str(uuid4())[:8].upper(),
            "participant_id": participant["participant_id"],
            "participant_name": participant["name"],
            "course_id": course["course_id"],
            "course_name": course["name"],
            "start_date": start_date,
            "attendance": [],
            "assessment_marks": None,
            "assessment_date": None,
            "created_at": date.today().isoformat()
        }

        self.data["enrollments"].append(enrollment)
        self.save()

        return enrollment

    def record_attendance(self, enrollment_id, session_date, status):
        enrollment = self.get_enrollment(enrollment_id)

        if not enrollment:
            raise ValueError("Enrollment not found.")

        session_date = valid_date(session_date, "Session date")

        if date.fromisoformat(session_date) < date.fromisoformat(
            enrollment["start_date"]
        ):
            raise ValueError("Session date cannot be before course start date.")

        if date.fromisoformat(session_date) > date.today():
            raise ValueError("Attendance cannot be recorded for a future date.")

        status = required_text(status, "Attendance status").title()

        if status not in ("Present", "Absent"):
            raise ValueError("Status must be Present or Absent.")

        if any(
            record["date"] == session_date
            for record in enrollment["attendance"]
        ):
            raise ValueError("Attendance for this date is already recorded.")

        enrollment["attendance"].append({
            "date": session_date,
            "status": status
        })

        enrollment["attendance"].sort(key=lambda record: record["date"])
        self.save()

        return enrollment

    def record_assessment(self, enrollment_id, marks, assessment_date):
        enrollment = self.get_enrollment(enrollment_id)

        if not enrollment:
            raise ValueError("Enrollment not found.")

        marks = valid_marks(marks)
        assessment_date = valid_date(assessment_date, "Assessment date")

        if date.fromisoformat(assessment_date) < date.fromisoformat(
            enrollment["start_date"]
        ):
            raise ValueError("Assessment cannot be before course start date.")

        if date.fromisoformat(assessment_date) > date.today():
            raise ValueError("Assessment date cannot be in the future.")

        enrollment["assessment_marks"] = marks
        enrollment["assessment_date"] = assessment_date

        self.save()
        return enrollment

    def attendance_summary(self, enrollment):
        records = enrollment["attendance"]
        total = len(records)

        present = sum(
            1 for record in records
            if record["status"] == "Present"
        )

        percentage = round(
            (present / total) * 100, 2
        ) if total else 0

        return {
            "total_sessions": total,
            "present": present,
            "absent": total - present,
            "percentage": percentage
        }

    def get_enrollment_status(self, enrollment):
        attendance = self.attendance_summary(enrollment)

        marks = enrollment["assessment_marks"]

        if marks is None:
            return "Assessment Pending"

        if attendance["total_sessions"] == 0:
            return "Attendance Pending"

        if attendance["percentage"] < self.MINIMUM_ATTENDANCE:
            return "Attendance Insufficient"

        if marks < self.PASSING_MARKS:
            return "Assessment Failed"

        return "Completed"

    def generate_certificate(self, enrollment_id):
        enrollment = self.get_enrollment(enrollment_id)

        if not enrollment:
            raise ValueError("Enrollment not found.")

        if self.get_enrollment_status(enrollment) != "Completed":
            raise ValueError(
                "Certificate cannot be generated. "
                "The participant must meet attendance and assessment requirements."
            )

        existing = next(
            (
                certificate for certificate in self.data["certificates"]
                if certificate["enrollment_id"] == enrollment["enrollment_id"]
            ),
            None
        )

        if existing:
            raise ValueError("Certificate has already been generated.")

        certificate = {
            "certificate_id": "CERT-" + str(uuid4())[:8].upper(),
            "enrollment_id": enrollment["enrollment_id"],
            "participant_id": enrollment["participant_id"],
            "participant_name": enrollment["participant_name"],
            "course_id": enrollment["course_id"],
            "course_name": enrollment["course_name"],
            "issue_date": date.today().isoformat(),
            "assessment_marks": enrollment["assessment_marks"],
            "attendance_percentage": self.attendance_summary(
                enrollment
            )["percentage"]
        }

        self.data["certificates"].append(certificate)
        self.save()

        return certificate

    def search_participants(self, keyword):
        keyword = keyword.strip().lower()

        return [
            person for person in self.data["participants"]
            if keyword in person["participant_id"].lower()
            or keyword in person["name"].lower()
            or keyword in person["email"].lower()
            or keyword in person["department"].lower()
        ]

    def get_course_enrollments(self, course_id):
        course_id = course_id.strip().upper()

        return [
            enrollment for enrollment in self.data["enrollments"]
            if enrollment["course_id"] == course_id
        ]

    def get_summary(self):
        enrollments = self.data["enrollments"]

        completed = sum(
            1 for enrollment in enrollments
            if self.get_enrollment_status(enrollment) == "Completed"
        )

        return {
            "total_courses": len(self.data["courses"]),
            "total_participants": len(self.data["participants"]),
            "total_enrollments": len(enrollments),
            "completed": completed,
            "in_progress": len(enrollments) - completed,
            "certificates": len(self.data["certificates"])
        }

    def export_csv(self, filename, fields, records):
        export_dir = Path(__file__).parent / "exports"
        export_dir.mkdir(exist_ok=True)

        file_path = export_dir / filename

        with file_path.open(
            "w", newline="", encoding="utf-8-sig"
        ) as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()

            for record in records:
                writer.writerow({
                    field: record.get(field, "")
                    for field in fields
                })

        return file_path

    def export_participants(self):
        return self.export_csv(
            "participants.csv",
            [
                "participant_id", "name", "email",
                "department", "registered_at"
            ],
            self.data["participants"]
        )

    def export_enrollments(self):
        records = []

        for enrollment in self.data["enrollments"]:
            attendance = self.attendance_summary(enrollment)

            records.append({
                "enrollment_id": enrollment["enrollment_id"],
                "participant_id": enrollment["participant_id"],
                "participant_name": enrollment["participant_name"],
                "course_id": enrollment["course_id"],
                "course_name": enrollment["course_name"],
                "start_date": enrollment["start_date"],
                "total_sessions": attendance["total_sessions"],
                "present": attendance["present"],
                "absent": attendance["absent"],
                "attendance_percentage": attendance["percentage"],
                "assessment_marks": enrollment["assessment_marks"],
                "status": self.get_enrollment_status(enrollment)
            })

        return self.export_csv(
            "enrollments.csv",
            [
                "enrollment_id", "participant_id", "participant_name",
                "course_id", "course_name", "start_date",
                "total_sessions", "present", "absent",
                "attendance_percentage", "assessment_marks", "status"
            ],
            records
        )

    def export_certificates(self):
        return self.export_csv(
            "certificates.csv",
            [
                "certificate_id", "enrollment_id",
                "participant_id", "participant_name",
                "course_id", "course_name", "issue_date",
                "assessment_marks", "attendance_percentage"
            ],
            self.data["certificates"]
        )
