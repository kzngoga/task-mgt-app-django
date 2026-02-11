"""Email notification helpers."""

from django.core.mail import send_mail


def send_task_assigned(task):
    send_mail(
        subject=f"New Task Assigned: {task.title}",
        message=(
            f"Hi {task.assigned_to},\n\n"
            f"A new task has been assigned to you.\n\n"
            f"Title: {task.title}\n"
            f"Project: {task.project.name}\n"
            f"Priority: {task.get_priority_display()}\n"
            f"Due date: {task.due_date}\n\n"
            f"Description:\n{task.description or 'N/A'}"
        ),
        from_email=None,
        recipient_list=[task.assigned_email],
        fail_silently=False,
    )


def send_task_completed(task):
    send_mail(
        subject=f"Task Completed: {task.title}",
        message=(
            f"Hi {task.assigned_to},\n\n"
            f"Congratulations! This task has been marked as completed.\n\n"
            f"Title: {task.title}\n"
            f"Project: {task.project.name}"
        ),
        from_email=None,
        recipient_list=[task.assigned_email],
        fail_silently=False,
    )


def send_urgent_task(task):
    send_mail(
        subject="URGENT: New High Priority Task",
        message=(
            f"Hi {task.assigned_to},\n\n"
            f"An urgent task has been assigned to you.\n\n"
            f"Title: {task.title}\n"
            f"Project: {task.project.name}\n"
            f"Due date: {task.due_date}\n\n"
            f"Description:\n{task.description or 'N/A'}"
        ),
        from_email=None,
        recipient_list=[task.assigned_email],
        fail_silently=False,
    )
