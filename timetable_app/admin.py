from django.contrib import admin
from .models import Classroom, Faculty, Subject, Batch, TimetableEntry

admin.site.register(Classroom)
admin.site.register(Faculty)
admin.site.register(Subject)
admin.site.register(Batch)
admin.site.register(TimetableEntry)
