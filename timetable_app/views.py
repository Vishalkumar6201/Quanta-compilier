# # from rest_framework.decorators import api_view
# # from rest_framework.response import Response
# # from .models import Classroom, Faculty, Subject, Batch, TimetableEntry
# # from datetime import time

# # @api_view(['POST'])
# # def generate_timetable(request):
# #     days = ["Monday","Tuesday","Wednesday","Thursday","Friday"]
# #     start_times = [time(9,0), time(10,0), time(11,0), time(12,0), time(14,0)]

# #     TimetableEntry.objects.all().delete()
# #     batches = Batch.objects.all()
# #     subjects = Subject.objects.all()

# #     for batch in batches:
# #         for i, subject in enumerate(subjects):
# #             faculty = Faculty.objects.filter(subjects=subject).first()
# #             classroom = Classroom.objects.first()
# #             day = days[i % len(days)]
# #             start = start_times[i % len(start_times)]
# #             end = time(start.hour + 1, start.minute)
# #             TimetableEntry.objects.create(
# #                 classroom=classroom,
# #                 batch=batch,
# #                 subject=subject,
# #                 faculty=faculty,
# #                 day=day,
# #                 start_time=start,
# #                 end_time=end,
# #                 fixed=False
# #             )
# #     return Response({"message": "Timetable generated successfully"})

# # @api_view(['GET'])
# # def get_timetable(request):
# #     entries = TimetableEntry.objects.all()
# #     data = []
# #     for e in entries:
# #         data.append({
# #             "batch": e.batch.name,
# #             "subject": e.subject.name,
# #             "faculty": e.faculty.name,
# #             "classroom": e.classroom.name,
# #             "day": e.day,
# #             "start_time": str(e.start_time),
# #             "end_time": str(e.end_time),
# #             "fixed": e.fixed
# #         })
# #     return Response(data)


# from django.http import JsonResponse
# from .models import TimetableEntry, Batch, Subject, Classroom
# import random

# def generate_timetable(request):
#     # Purana data clear kar do
#     TimetableEntry.objects.all().delete()

#     days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
#     slots = ["9-10", "10-11", "11-12", "1-2", "2-3"]

#     batches = Batch.objects.all()
#     subjects = list(Subject.objects.all())
#     classrooms = list(Classroom.objects.all())

#     if not batches or not subjects or not classrooms:
#         return JsonResponse({"error": "Please add batches, subjects, and classrooms first."}, status=400)

#     for batch in batches:
#         for day in days:
#             for slot in slots:
#                 subject = random.choice(subjects)
#                 classroom = random.choice(classrooms)

#                 TimetableEntry.objects.create(
#                     batch=batch,
#                     subject=subject,
#                     classroom=classroom,
#                     day=day,
#                     slot=slot
#                 )

#     return JsonResponse({"status": "success", "message": "Timetable generated!"})

from django.http import JsonResponse
from .models import TimetableEntry, Batch, Subject, Classroom
import random

def generate_timetable(request):
    TimetableEntry.objects.all().delete()

    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    slots = ["9-10", "10-11", "11-12", "1-2", "2-3"]

    batches = Batch.objects.all()
    subjects = list(Subject.objects.all())
    classrooms = list(Classroom.objects.all())

    if not batches or not subjects or not classrooms:
        return JsonResponse({"error": "Please add batches, subjects, and classrooms first."}, status=400)

    for batch in batches:
        for day in days:
            for slot in slots:
                subject = random.choice(subjects)
                classroom = random.choice(classrooms)

                TimetableEntry.objects.create(
                    batch=batch,
                    subject=subject,
                    classroom=classroom,
                    day=day,
                    slot=slot
                )

    return JsonResponse({"status": "success", "message": "Timetable generated!"})


def timetable_list(request):
    entries = TimetableEntry.objects.all().values(
        "batch__name", "subject__name", "classroom__name", "day", "slot"
    )
    return JsonResponse(list(entries), safe=False)
