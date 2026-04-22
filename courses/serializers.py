from rest_framework import serializers
from django.urls import reverse

from courses.models import Course, Lesson


class LessonSerializer(serializers.ModelSerializer):
    video_url = serializers.SerializerMethodField()

    def get_video_url(self, obj: Lesson) -> str:
        if obj.uploaded_video:
            request = self.context.get("request")
            stream_path = reverse("lesson-video-stream", kwargs={"pk": obj.pk})
            if request is not None:
                return request.build_absolute_uri(stream_path)
            return stream_path
        return ""

    class Meta:
        model = Lesson
        fields = (
            "id",
            "title",
            "lesson_type",
            "video_url",
            "document_format",
            "document_content",
        )


class CourseListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ("id", "name", "short_description")


class CourseDetailSerializer(serializers.ModelSerializer):
    lessons = LessonSerializer(many=True, read_only=True)

    class Meta:
        model = Course
        fields = ("id", "name", "short_description", "lessons")
