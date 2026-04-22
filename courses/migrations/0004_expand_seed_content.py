from django.db import migrations


PYTHON_LONG_DOC = """# Python từ cơ bản đến ứng dụng

## Mục tiêu bài học
- Hiểu biến, kiểu dữ liệu, điều kiện, vòng lặp
- Biết tách hàm và tổ chức module
- Đọc/ghi file và xử lý lỗi

## 1. Biến và kiểu dữ liệu
Python hỗ trợ int, float, bool, str, list, tuple, dict, set.

```python
name = "Đức Việt"
age = 20
skills = ["python", "django", "flutter"]
print(name, age, skills)
```

## 2. Cấu trúc điều kiện
```python
score = 8.2
if score >= 8:
    print("Giỏi")
elif score >= 6.5:
    print("Khá")
else:
    print("Trung bình")
```

## 3. Vòng lặp
```python
for i in range(1, 6):
    print("Bài", i)
```

## 4. Ham
```python
def greet(name: str) -> str:
    return f"Xin chào {name}"

print(greet("Bạn"))
```

## 5. Xử lý lỗi
```python
try:
    x = int("10")
except ValueError:
    print("Dữ liệu không hợp lệ")
```

## Kết luận
Sau bài này, bạn có thể tiếp tục học Django REST Framework để xây dựng API.
"""

DJANGO_HTML_DOC = """
<h1>Django REST API theo Service Layer</h1>
<p>Tài liệu này mô tả cách tổ chức backend để dễ mở rộng và dễ kiểm thử.</p>

<h2>1. Kiến trúc đề xuất</h2>
<ul>
  <li><b>views.py</b>: tiếp nhận request/response</li>
  <li><b>serializers.py</b>: validate input, format output</li>
  <li><b>services.py</b>: nghiệp vụ ghi dữ liệu</li>
  <li><b>selectors.py</b>: truy vấn đọc dữ liệu</li>
</ul>

<h2>2. Ví dụ endpoint</h2>
<pre><code>GET /api/courses/
GET /api/courses/&lt;id&gt;/
GET /api/search/?q=python
</code></pre>

<h2>3. Lưu ý hiệu năng</h2>
<ul>
  <li>Dùng select_related/prefetch_related</li>
  <li>Tránh N+1 query</li>
  <li>Phân trang cho danh sách lớn</li>
</ul>

<h2>4. Bảo mật</h2>
<p>Validate input tại serializer, tránh lộ thông tin nội bộ trong lỗi API.</p>
"""

FLUTTER_LONG_DOC = """# Flutter UI và state cơ bản

## Các phần chính
- Widget tree
- State management
- Navigation
- Async API call

## Ví dụ gọi API
```dart
final response = await http.get(Uri.parse('$baseUrl/courses/'));
if (response.statusCode == 200) {
  // parse json
}
```

## Tổ chức màn hình
1. CourseListScreen
2. CourseDetailScreen
3. LessonDetailScreen

## Mẹo UI
- Dùng spacing nhất quán 8/12/16
- Sử dụng card bo góc để đọc dễ nhìn
- Thêm loading/error state rõ ràng
"""


def seed_long_content(apps, schema_editor):
    Course = apps.get_model("courses", "Course")
    Lesson = apps.get_model("courses", "Lesson")

    python_course, _ = Course.objects.get_or_create(
        name="Python căn bản",
        defaults={"short_description": "Nhập môn Python cho người mới bắt đầu."},
    )
    python_course.short_description = (
        "Lộ trình Python từ cơ bản đến xây dựng API thực tế với ví dụ dễ hiểu."
    )
    python_course.save(update_fields=["short_description"])

    Lesson.objects.update_or_create(
        course=python_course,
        title="Video: Tổng quan khóa học Python",
        defaults={
            "lesson_type": "video",
            "video_url": "",
            "document_format": "",
            "document_content": "",
        },
    )
    Lesson.objects.update_or_create(
        course=python_course,
        title="Tài liệu: Python căn bản đầy đủ",
        defaults={
            "lesson_type": "document",
            "video_url": "",
            "document_format": "markdown",
            "document_content": PYTHON_LONG_DOC,
        },
    )

    backend_course, _ = Course.objects.get_or_create(
        name="Django REST thực chiến",
        defaults={
            "short_description": "Xây dựng backend API với Django REST Framework."
        },
    )
    Lesson.objects.update_or_create(
        course=backend_course,
        title="Tài liệu: Kiến trúc backend Django",
        defaults={
            "lesson_type": "document",
            "video_url": "",
            "document_format": "html",
            "document_content": DJANGO_HTML_DOC,
        },
    )
    Lesson.objects.update_or_create(
        course=backend_course,
        title="Tài liệu: API design và test",
        defaults={
            "lesson_type": "document",
            "video_url": "",
            "document_format": "markdown",
            "document_content": (
                "## API design checklist\n\n"
                "- Định nghĩa contract input/output\n"
                "- Có status code rõ ràng\n"
                "- Có test cho case thành công và thất bại\n"
                "- Có tài liệu sử dụng endpoint"
            ),
        },
    )

    flutter_course, _ = Course.objects.get_or_create(
        name="Flutter căn bản",
        defaults={"short_description": "Lập trình mobile đa nền tảng bằng Flutter."},
    )
    flutter_course.short_description = (
        "Học cách xây dựng giao diện đẹp, gọi API và xử lý state cho app học tập."
    )
    flutter_course.save(update_fields=["short_description"])

    Lesson.objects.update_or_create(
        course=flutter_course,
        title="Tài liệu: Flutter UI/UX căn bản",
        defaults={
            "lesson_type": "document",
            "video_url": "",
            "document_format": "markdown",
            "document_content": FLUTTER_LONG_DOC,
        },
    )
    Lesson.objects.update_or_create(
        course=flutter_course,
        title="Video: Demo ứng dụng Flutter",
        defaults={
            "lesson_type": "video",
            "video_url": "",
            "document_format": "",
            "document_content": "",
        },
    )


def rollback_seed_long_content(apps, schema_editor):
    Course = apps.get_model("courses", "Course")
    Lesson = apps.get_model("courses", "Lesson")
    Lesson.objects.filter(
        title__in=[
            "Video: Tổng quan khóa học Python",
            "Tài liệu: Python căn bản đầy đủ",
            "Tài liệu: Kiến trúc backend Django",
            "Tài liệu: API design và test",
            "Tài liệu: Flutter UI/UX căn bản",
            "Video: Demo ứng dụng Flutter",
        ]
    ).delete()
    Course.objects.filter(name="Django REST thực chiến").delete()


class Migration(migrations.Migration):
    dependencies = [
        ("courses", "0003_lesson_uploaded_video"),
    ]

    operations = [
        migrations.RunPython(seed_long_content, rollback_seed_long_content),
    ]
