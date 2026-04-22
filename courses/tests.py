from django.urls import reverse
from django.core.files.uploadedfile import SimpleUploadedFile
from rest_framework import status
from rest_framework.test import APITestCase

from courses.models import Course, Lesson


class CourseApiTests(APITestCase):
    @classmethod
    def setUpTestData(cls) -> None:
        course = Course.objects.create(
            name="Python can ban",
            short_description="Khoa hoc nhap mon Python",
        )
        Lesson.objects.create(
            course=course,
            title="Gioi thieu Python",
            lesson_type=Lesson.LessonType.VIDEO,
            video_url="https://www.youtube.com/watch?v=rfscVS0vtbw",
            uploaded_video=SimpleUploadedFile(
                "sample.mp4",
                b"\x00\x00\x00\x18ftypmp42\x00\x00\x00\x00mp42",
                content_type="video/mp4",
            ),
        )
        Lesson.objects.create(
            course=course,
            title="Tai lieu tong hop Python",
            lesson_type=Lesson.LessonType.DOCUMENT,
            document_format=Lesson.DocumentFormat.MARKDOWN,
            document_content="# Python\n\nNoi dung tai lieu.",
        )

    def test_courses_list_returns_items(self) -> None:
        response = self.client.get(reverse("course-list"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)

    def test_course_detail_contains_lessons(self) -> None:
        list_response = self.client.get(reverse("course-list"))
        self.assertEqual(list_response.status_code, status.HTTP_200_OK)
        first_course_id = list_response.data[0]["id"]

        detail_response = self.client.get(
            reverse("course-detail", kwargs={"pk": first_course_id})
        )
        self.assertEqual(detail_response.status_code, status.HTTP_200_OK)
        self.assertIn("lessons", detail_response.data)
        self.assertGreaterEqual(len(detail_response.data["lessons"]), 1)

    def test_search_finds_course_and_lesson(self) -> None:
        response = self.client.get(reverse("course-search"), {"q": "python"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("courses", response.data)
        self.assertIn("lessons", response.data)

    def test_uploaded_video_stream_supports_byte_ranges(self) -> None:
        lesson = Lesson.objects.filter(uploaded_video__gt="").first()
        self.assertIsNotNone(lesson)
        response = self.client.get(
            reverse("lesson-video-stream", kwargs={"pk": lesson.id}),
            HTTP_RANGE="bytes=0-1023",
        )
        self.assertEqual(response.status_code, status.HTTP_206_PARTIAL_CONTENT)
        self.assertEqual(response.headers.get("Accept-Ranges"), "bytes")
        self.assertTrue(response.headers.get("Content-Range", "").startswith("bytes "))
