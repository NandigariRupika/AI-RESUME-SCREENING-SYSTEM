from django.db import models


class Resume(models.Model):

    name = models.CharField(max_length=100)

    email = models.EmailField()

    phone = models.CharField(max_length=15)

    skills = models.TextField()

    resume_file = models.FileField(upload_to='resumes/')


    # AI extracted data
    resume_text = models.TextField(
        blank=True,
        null=True
    )

    extracted_skills = models.TextField(
        blank=True,
        null=True
    )


    def __str__(self):
        return self.name