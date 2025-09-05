# from django.db import models

# class Classroom(models.Model):
#     name = models.CharField(max_length=50)
#     capacity = models.IntegerField()

# class Faculty(models.Model):
#     name = models.CharField(max_length=100)
#     subjects = models.ManyToManyField('Subject')
#     leaves_per_month = models.IntegerField(default=1)

# class Subject(models.Model):
#     name = models.CharField(max_length=100)

# class Batch(models.Model):
#     name = models.CharField(max_length=50)
#     students_count = models.IntegerField()

# class TimetableEntry(models.Model):
#     classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE)
#     batch = models.ForeignKey(Batch, on_delete=models.CASCADE)
#     subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
#     faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE)
#     day = models.CharField(max_length=20)
#     start_time = models.TimeField()
#     end_time = models.TimeField()
#     fixed = models.BooleanField(default=False)

from django.db import models

class Classroom(models.Model):
    name = models.CharField(max_length=100)
    capacity = models.IntegerField(null=True, blank=True)
    #   capacity = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return self.name


class Faculty(models.Model):
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Batch(models.Model):
    name = models.CharField(max_length=100)
    students_count = models.IntegerField()
    


    def __str__(self):
        return self.name


# class Subject(models.Model):
#     name = models.CharField(max_length=100)
    
    
# class Subject(models.Model):
#     name = models.CharField(max_length=100)
#     faculty = models.ForeignKey("Faculty", on_delete=models.CASCADE)
#     batch = models.ForeignKey("Batch", on_delete=models.CASCADE)  # 👈 ye add karo


#     def __str__(self):
#         return self.name

# class Subject(models.Model):
#     name = models.CharField(max_length=100)
#     faculty = models.ForeignKey("Faculty", on_delete=models.CASCADE)
#     batch = models.ForeignKey("Batch", on_delete=models.CASCADE)  # 👈 yeh add karo

#     def __str__(self):
#         return f"{self.name} ({self.batch.name})"


class Subject(models.Model):
    name = models.CharField(max_length=100)
    faculty = models.ForeignKey(
        "Faculty",
        on_delete=models.CASCADE,
        related_name="subjects"   # 👈 ye add karo
    )
    batch = models.ForeignKey(
        "Batch",
        on_delete=models.CASCADE,
        related_name="subjects"   # 👈 isse har batch ke subjects milenge
    )

    def __str__(self):
        return f"{self.name} ({self.batch.name})"



# class TimetableEntry(models.Model):
#     batch = models.ForeignKey(Batch, on_delete=models.CASCADE)
#     subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
#     faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE)
#     classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE)
#     day = models.CharField(max_length=20)
#     time = models.CharField(max_length=20)
    
    
class TimetableEntry(models.Model):
    batch = models.ForeignKey(Batch, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE)
    day = models.CharField(max_length=20)
    slot = models.CharField(max_length=20)   # 👈 Add this

    

    def __str__(self):
        return f"{self.batch} - {self.subject} - {self.day} {self.slot}"
