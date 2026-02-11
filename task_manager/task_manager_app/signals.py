"""Django signals for task notifications."""

from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver

from .models import Task
from . import emails

_old_task_status = {}


@receiver(pre_save, sender=Task)
def store_old_status(sender, instance, **kwargs):
    if instance.pk:
        try:
            old = Task.objects.get(pk=instance.pk)
            _old_task_status[instance.pk] = old.status
        except Task.DoesNotExist:
            pass


@receiver(post_save, sender=Task)
def send_task_notifications(sender, instance, created, **kwargs):
    old_status = _old_task_status.pop(instance.pk, None)

    if created:
        emails.send_task_assigned(instance)
        if instance.priority == "urgent":
            emails.send_urgent_task(instance)

    if not created and old_status != "completed" and instance.status == "completed":
        emails.send_task_completed(instance)
