from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Notice

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("dashboard")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")


def logout_view(request):
    logout(request)
    return redirect("login")


@login_required
def dashboard(request):
    notices = Notice.objects.all().order_by("-created_at")
    return render(request, "dashboard.html", {"notices": notices})


@login_required
def add_notice(request):
    if request.method == "POST":
        title = request.POST.get("title")
        message = request.POST.get("message")

        if title and message:
            Notice.objects.create(
                title=title,
                message=message,
                created_by=request.user
            )
            messages.success(request, "Notice added successfully")
        else:
            messages.error(request, "Both title and message required")

    return redirect("dashboard")


@login_required
def delete_notice(request, notice_id):
    notice = get_object_or_404(Notice, id=notice_id)

    # permission check optional
    if request.user == notice.created_by or request.user.is_staff:
        notice.delete()
        messages.success(request, "Notice deleted")
    else:
        messages.error(request, "No permission")

    return redirect("dashboard")
