from django.db import models


class Course(models.Model):
    name = models.CharField(max_length=255)
    short_description = models.TextField()

    def __str__(self) -> str:
        return self.name


class Lesson(models.Model):
    class LessonType(models.TextChoices):
        VIDEO = "video", "Video"
        DOCUMENT = "document", "Document"

    class DocumentFormat(models.TextChoices):
        MARKDOWN = "markdown", "Markdown"
        HTML = "html", "HTML"

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="lessons",
    )
    title = models.CharField(max_length=255)
    lesson_type = models.CharField(max_length=20, choices=LessonType.choices)
    video_url = models.URLField(blank=True)
    uploaded_video = models.FileField(upload_to="lesson_videos/", blank=True)
    document_format = models.CharField(
        max_length=20,
        choices=DocumentFormat.choices,
        blank=True,
    )
    document_content = models.TextField(blank=True)

    def clean(self):
        from django.core.exceptions import ValidationError

        errors = {}
        if self.lesson_type == self.LessonType.VIDEO and not self.uploaded_video:
            errors["uploaded_video"] = "Video lesson must have uploaded_video."
        if self.lesson_type == self.LessonType.DOCUMENT and not self.document_content.strip():
            errors["document_content"] = "Document lesson must have content."
        if errors:
            raise ValidationError(errors)

    def __str__(self) -> str:
        return self.title
