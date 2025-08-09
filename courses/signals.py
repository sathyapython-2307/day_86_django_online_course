from django.db.models.signals import post_delete
from django.dispatch import receiver
from .models import StudentProfile, InstructorProfile
import os

@receiver(post_delete, sender=StudentProfile)
def delete_student_avatar(sender, instance, **kwargs):
    try:
        if instance.avatar and instance.avatar.path and os.path.isfile(instance.avatar.path):
            os.remove(instance.avatar.path)
    except Exception:
        pass

@receiver(post_delete, sender=InstructorProfile)
def delete_instructor_avatar(sender, instance, **kwargs):
    try:
        if instance.avatar and instance.avatar.path and os.path.isfile(instance.avatar.path):
            os.remove(instance.avatar.path)
    except Exception:
        pass
