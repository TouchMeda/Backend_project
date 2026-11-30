from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.shortcuts import get_object_or_404
from django.urls import reverse, reverse_lazy
from django.views.generic import (
    CreateView, DeleteView, DetailView, ListView, UpdateView,
)
from .models import Incident, IncidentComment

INCIDENT_FIELDS = [
	"server",
	"title",
	"description",
	"severity",
	"status",
	"assignee"
	]

class IncidentListView(LoginRequiredMixin, ListView):

    model = Incident


	def get_queryset(self):
        qs = Incident.objects.select_related("server", "assignee")
        status = self.request.GET.get("status")
        severity = self.request.GET.get("severity")
        if status in Incident.Status.values:
            qs = qs.filter(status=status)
        if severity in Incident.Severity.values:
            qs = qs.filter(severity=severity)
        return qs
        
        
	def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["statuses"] = Incident.Status.choices
        context["severities"] = Incident.Severity.choices
        context["current_status"] = self.request.GET.get("status", "")
        context["current_severity"] = self.request.GET.get("severity", "")
        return context


       
class IncidentDetailView(LoginRequiredMixin, DetailView):
    model = Incident

    def get_queryset(self):
        return Incident.objects.select_related(
        	"server", "assignee").prefetch_related(
            "comments__author"
        )       
       
       
class IncidentCreateView(PermissionRequiredMixin, CreateView):
    model = Incident
    fields = INCIDENT_FIELDS
    permission_required = "incidents.add_incident"
    template_name = "form.html"
    extra_context = {"title": "Новый инцидент"}


class IncidentUpdateView(PermissionRequiredMixin, UpdateView):
    model = Incident
    fields = INCIDENT_FIELDS
    permission_required = "incidents.change_incident"
    template_name = "form.html"
    extra_context = {"title": "Редактирование инцидента"}


class IncidentDeleteView(PermissionRequiredMixin, DeleteView):
    model = Incident
    permission_required = "incidents.delete_incident"
    template_name = "confirm_delete.html"
    success_url = reverse_lazy("incident_list")


class CommentCreateView(LoginRequiredMixin, CreateView):
    model = IncidentComment
    fields = ["text"]
    template_name = "form.html"
    extra_context = {"title": "Новый комментарий"}


    def form_valid(self, form):
        form.instance.incident = get_object_or_404(Incident, pk=self.kwargs["pk"])
        form.instance.author = self.request.user
        return super().form_valid(form)


    def get_success_url(self):
        return reverse("incident_detail", kwargs={"pk": self.kwargs["pk"]})

        
