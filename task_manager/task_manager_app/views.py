from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
    TemplateView,
)
from django.db.models import Count
from django.db.models.functions import TruncWeek
from django.utils import timezone

from .models import Project, Task
from .forms import ProjectForm, TaskForm


# Dashboard
class DashboardView(TemplateView):
    """Main dashboard with summary stats and charts."""

    template_name = "dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["total_projects"] = Project.objects.count()
        context["total_tasks"] = Task.objects.count()
        context["completed_tasks"] = Task.objects.filter(status="completed").count()
        context["overdue_tasks"] = Task.objects.filter(
            status__in=["todo", "in_progress", "blocked"],
            due_date__lt=timezone.now().date(),
        ).count()

        # Chart 1: Tasks by Status
        status_order = ["todo", "in_progress", "completed", "blocked"]
        status_labels = ["To Do", "In Progress", "Completed", "Blocked"]
        status_counts = dict(
            Task.objects.values("status")
            .annotate(c=Count("id"))
            .values_list("status", "c")
        )
        context["chart_tasks_by_status"] = {
            "labels": status_labels,
            "data": [status_counts.get(s, 0) for s in status_order],
        }

        # Chart 2: Task Completion Trend (completed per week)
        completed = (
            Task.objects.filter(completed_date__isnull=False)
            .annotate(week=TruncWeek("completed_date"))
            .values("week")
            .annotate(c=Count("id"))
            .order_by("week")
        )
        context["chart_completion_trend"] = {
            "labels": [c["week"].strftime("%Y-%m-%d") for c in completed],
            "data": [c["c"] for c in completed],
        }
        if not context["chart_completion_trend"]["labels"]:
            context["chart_completion_trend"] = {"labels": ["No data yet"], "data": [0]}

        # Chart 3: Tasks by Priority
        priority_order = ["low", "medium", "high", "urgent"]
        priority_labels = ["Low", "Medium", "High", "Urgent"]
        priority_counts = dict(
            Task.objects.values("priority")
            .annotate(c=Count("id"))
            .values_list("priority", "c")
        )
        context["chart_tasks_by_priority"] = {
            "labels": priority_labels,
            "data": [priority_counts.get(p, 0) for p in priority_order],
        }

        # Chart 4: Tasks per Project
        projects = Project.objects.annotate(c=Count("tasks")).order_by("-c")
        context["chart_tasks_per_project"] = {
            "labels": [p.name for p in projects],
            "data": [p.c for p in projects],
        }
        if not context["chart_tasks_per_project"]["labels"]:
            context["chart_tasks_per_project"] = {
                "labels": ["No projects"],
                "data": [0],
            }

        return context


# Project CRUD
class ProjectListView(ListView):
    """List all projects."""

    model = Project
    template_name = "projects_list.html"
    context_object_name = "projects"

    def get_queryset(self):
        return Project.objects.annotate(task_count=Count("tasks"))


class ProjectDetailView(DetailView):
    """Show single project with its tasks."""

    model = Project
    template_name = "project_detail.html"
    context_object_name = "project"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["tasks"] = self.object.tasks.all()
        return context


class ProjectCreateView(CreateView):
    """Create new project."""

    model = Project
    form_class = ProjectForm
    template_name = "project_form.html"
    success_url = reverse_lazy("project_list")


class ProjectUpdateView(UpdateView):
    """Update existing project."""

    model = Project
    form_class = ProjectForm
    template_name = "project_form.html"
    context_object_name = "project"
    success_url = reverse_lazy("project_list")


class ProjectDeleteView(DeleteView):
    """Delete project."""

    model = Project
    template_name = "project_confirm_delete.html"
    context_object_name = "project"
    success_url = reverse_lazy("project_list")


# Task CRUD
class TaskListView(ListView):
    """List all tasks."""

    model = Task
    template_name = "tasks_list.html"
    context_object_name = "tasks"
    paginate_by = 20


class TaskDetailView(DetailView):
    """Show single task."""

    model = Task
    template_name = "task_detail.html"
    context_object_name = "task"


class TaskCreateView(CreateView):
    """Create new task."""

    model = Task
    form_class = TaskForm
    template_name = "task_form.html"
    success_url = reverse_lazy("task_list")

    def get_initial(self):
        initial = super().get_initial()
        project_id = self.request.GET.get("project")
        if project_id:
            initial["project"] = project_id
        return initial


class TaskUpdateView(UpdateView):
    """Update existing task."""

    model = Task
    form_class = TaskForm
    template_name = "task_form.html"
    context_object_name = "task"
    success_url = reverse_lazy("task_list")


class TaskDeleteView(DeleteView):
    """Delete task."""

    model = Task
    template_name = "task_confirm_delete.html"
    context_object_name = "task"
    success_url = reverse_lazy("task_list")
