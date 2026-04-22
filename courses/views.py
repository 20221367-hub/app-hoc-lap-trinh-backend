import os

from django.http import Http404, HttpResponse
from django.db.models import Q
from django.shortcuts import get_object_or_404
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView

from courses.models import Course, Lesson
from courses.serializers import (
    CourseDetailSerializer,
    CourseListSerializer,
    LessonSerializer,
)


class CourseListView(generics.ListAPIView):
    queryset = Course.objects.all().order_by("id")
    serializer_class = CourseListSerializer


class CourseDetailView(generics.RetrieveAPIView):
    queryset = Course.objects.prefetch_related("lessons").all()
    serializer_class = CourseDetailSerializer


class SearchView(APIView):
    def get(self, request, *args, **kwargs):
        query = request.query_params.get("q", "").strip()
        course_queryset = Course.objects.all()
        lesson_queryset = Lesson.objects.select_related("course").all()

        if query:
            course_queryset = course_queryset.filter(name__icontains=query)
            lesson_queryset = lesson_queryset.filter(
                Q(title__icontains=query) | Q(course__name__icontains=query)
            )

        courses_data = CourseListSerializer(
            course_queryset, many=True, context={"request": request}
        ).data
        lessons_data = LessonSerializer(
            lesson_queryset, many=True, context={"request": request}
        ).data
        return Response(
            {"courses": courses_data, "lessons": lessons_data},
            status=status.HTTP_200_OK,
        )


class LessonVideoStreamView(APIView):
    def get(self, request, pk: int, *args, **kwargs) -> HttpResponse:
        lesson = get_object_or_404(Lesson, pk=pk)
        if not lesson.uploaded_video:
            raise Http404("Video not found")

        video_path = lesson.uploaded_video.path
        file_size = os.path.getsize(video_path)
        range_header = request.headers.get("Range", "")

        if not range_header.startswith("bytes="):
            with open(video_path, "rb") as stream:
                response = HttpResponse(stream.read(), content_type="video/mp4")
            response["Content-Length"] = str(file_size)
            response["Accept-Ranges"] = "bytes"
            return response

        start_str, end_str = range_header.replace("bytes=", "").split("-", maxsplit=1)
        start = int(start_str) if start_str else 0
        end = int(end_str) if end_str else file_size - 1
        end = min(end, file_size - 1)
        chunk_size = end - start + 1

        with open(video_path, "rb") as stream:
            stream.seek(start)
            data = stream.read(chunk_size)

        response = HttpResponse(data, status=206, content_type="video/mp4")
        response["Content-Range"] = f"bytes {start}-{end}/{file_size}"
        response["Accept-Ranges"] = "bytes"
        response["Content-Length"] = str(chunk_size)
        return response
