from django.contrib import admin
from django.db.models import QuerySet

from courses.models import Course, Lesson


class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 0
    fields = ("title", "lesson_type", "uploaded_video", "document_format")


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "lesson_count")
    search_fields = ("name", "short_description")
    inlines = (LessonInline,)

    @admin.display(description="Lessons")
    def lesson_count(self, obj: Course) -> int:
        return obj.lessons.count()


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "course", "lesson_type", "document_format")
    list_filter = ("lesson_type", "document_format", "course")
    search_fields = ("title", "course__name")
    autocomplete_fields = ("course",)
    fields = (
        "course",
        "title",
        "lesson_type",
        "uploaded_video",
        "document_format",
        "document_content",
    )

    def get_queryset(self, request) -> QuerySet[Lesson]:
        return super().get_queryset(request).select_related("course")
