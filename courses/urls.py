from django.urls import path

from courses.views import CourseDetailView, CourseListView, LessonVideoStreamView, SearchView

urlpatterns = [
    path("courses/", CourseListView.as_view(), name="course-list"),
    path("courses/<int:pk>/", CourseDetailView.as_view(), name="course-detail"),
    path("search/", SearchView.as_view(), name="course-search"),
    path("lessons/<int:pk>/video/", LessonVideoStreamView.as_view(), name="lesson-video-stream"),
]
