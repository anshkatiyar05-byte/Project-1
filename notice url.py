from django.urls import path
from . import views

urlpatterns = [
    path("", views.login_view, name="login"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("add/", views.add_notice, name="add_notice"),
    path("delete/<int:notice_id>/", views.delete_notice, name="delete_notice"),
]
