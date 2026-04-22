from django.db import migrations


def seed_courses(apps, schema_editor):
    Course = apps.get_model("courses", "Course")
    Lesson = apps.get_model("courses", "Lesson")

    python_course, _ = Course.objects.get_or_create(
        name="Python can ban",
        defaults={"short_description": "Nhap mon Python cho nguoi moi bat dau."},
    )
    Lesson.objects.get_or_create(
        course=python_course,
        title="Video: Gioi thieu Python",
        defaults={
            "lesson_type": "video",
            "video_url": "https://www.youtube.com/watch?v=rfscVS0vtbw",
            "document_format": "",
            "document_content": "",
        },
    )
    Lesson.objects.get_or_create(
        course=python_course,
        title="Tai lieu tong hop Python",
        defaults={
            "lesson_type": "document",
            "video_url": "",
            "document_format": "markdown",
            "document_content": "# Python\n\n```python\nprint('hello')\n```",
        },
    )

    flutter_course, _ = Course.objects.get_or_create(
        name="Flutter can ban",
        defaults={"short_description": "Lap trinh mobile da nen tang bang Flutter."},
    )
    Lesson.objects.get_or_create(
        course=flutter_course,
        title="Video: Cai dat Flutter",
        defaults={
            "lesson_type": "video",
            "video_url": "https://www.youtube.com/watch?v=VPvVD8t02U8",
            "document_format": "",
            "document_content": "",
        },
    )
    Lesson.objects.get_or_create(
        course=flutter_course,
        title="Tai lieu widget can ban",
        defaults={
            "lesson_type": "document",
            "video_url": "",
            "document_format": "markdown",
            "document_content": "## Widget co ban\n\n- Text\n- Row\n- Column",
        },
    )


def unseed_courses(apps, schema_editor):
    Course = apps.get_model("courses", "Course")
    Course.objects.filter(name__in=["Python can ban", "Flutter can ban"]).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("courses", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_courses, unseed_courses),
    ]
