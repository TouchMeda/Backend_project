from django.urls import path

from . import views

urlpatterns = [
    path("", views.IncidentListView.as_view(), name="incident_list"),
    
    path("add/", views.IncidentCreateView.as_view(), name="incident_add"),
    
    path(
    	"<int:pk>/",
    	views.IncidentDetailView.as_view(),
    	name="incident_detail"
    	),
    	
    path(
    	"<int:pk>/edit/",
    	views.IncidentUpdateView.as_view(),
    	name="incident_edit"
    	),
    	
    path(
    	"<int:pk>/delete/",
    	views.IncidentDeleteView.as_view(),
    	name="incident_delete"
    	),
    	
    path(
    	"<int:pk>/comment/",
    	views.CommentCreateView.as_view(),
    	name="comment_add"
    	),
]
