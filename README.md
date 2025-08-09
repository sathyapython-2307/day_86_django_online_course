# online_course_platform

Quick start (local):
  cd online_course_platform
  python -m venv .venv
  source .venv/bin/activate  # on Windows: .venv\Scripts\activate
  pip install -r requirements.txt
  python manage.py makemigrations
  python manage.py migrate
  python manage.py createsuperuser  # optional
  python manage.py runserver

Notes:
- Signup at /signup/ asks role (student/instructor).
- Signup creates a corresponding profile exactly once (view checks before creating).
- Deleting a StudentProfile removes CourseProgress rows (CASCADE).
- Avatars are cleaned on profile deletion by post_delete signals.
- For Render: set SECRET_KEY and DEBUG=False in environment variables.
