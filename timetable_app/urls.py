# # # from django.urls import path
# # # from .views import generate_timetable, get_timetable

# # # urlpatterns = [
# # #     path('generate/', generate_timetable),
# # #     path('list/', get_timetable)
# # # ]

# # # from django.urls import path
# # # from . import views

# # # urlpatterns = [
# # #     path('generate/', views.generate_timetable, name='generate_timetable'),
# # #     path('list/', views.timetable_list, name='timetable_list'),
# # # ]
# # from django.http import JsonResponse
# # from .models import TimetableEntry

# # def timetable_list(request):
# #     entries = TimetableEntry.objects.all().values(
# #         "batch__name", "subject__name", "classroom__name", "day", "slot"
# #     )
# #     return JsonResponse(list(entries), safe=False)

# from django.http import JsonResponse
# from .models import TimetableEntry, Batch, Subject, Classroom
# import random

# def generate_timetable(request):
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


# def timetable_list(request):
#     entries = TimetableEntry.objects.all().values(
#         "batch__name", "subject__name", "classroom__name", "day", "slot"
#     )
#     return JsonResponse(list(entries), safe=False)

from django.urls import path
from . import views

urlpatterns = [
    path('generate/', views.generate_timetable, name='generate_timetable'),
    path('list/', views.timetable_list, name='timetable_list'),
]
