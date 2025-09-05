import os
import django
import json
import random

# Setup Django environment
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "backend.settings")
django.setup()

from timetable_app.models import Batch, Subject, Classroom, TimetableEntry

def generate_timetable():
    # Clear previous timetable
    TimetableEntry.objects.all().delete()

    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    slots = ["9-10", "10-11", "11-12", "1-2", "2-3"]

    batches = Batch.objects.all()
    classrooms = list(Classroom.objects.all())

    if not batches or not classrooms:
        print("Error: Add batches, subjects, and classrooms first.")
        return

    output = []

    for batch in batches:
        subjects = list(Subject.objects.filter(batch=batch))
        if not subjects:
            continue

        for day in days:
            for slot in slots:
                subject = random.choice(subjects)
                classroom = random.choice(classrooms)

                entry = TimetableEntry.objects.create(
                    batch=batch,
                    subject=subject,
                    classroom=classroom,
                    day=day,
                    slot=slot
                )

                output.append({
                    "batch": batch.name,
                    "subject": subject.name,
                    "faculty": subject.faculty.name,
                    "classroom": classroom.name,
                    "day": day,
                    "slot": slot
                })

    # Save as JSON
    with open("timetable.json", "w") as f:
        json.dump(output, f, indent=4)
    
    print("Timetable generated and saved to timetable.json!")

if __name__ == "__main__":
    generate_timetable()
