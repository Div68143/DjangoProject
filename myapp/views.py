from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.utils.timezone import localdate
from django.db.models import F
from .forms import RegisterForm, TaskForm
from .models import Task


def register_user(request):
    form = RegisterForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("login")
    return render(
        request,
        "myapp/account.html",
        dict(form=form, heading="Create account", other="login"),
    )


def login_user(request):
    form = AuthenticationForm(
        request, data=request.POST if request.method == "POST" else None
    )
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        return redirect("home")
    return render(
        request,
        "myapp/account.html",
        dict(form=form, heading="Sign in", other="register"),
    )


@require_POST
def logout_user(request):
    logout(request)
    return redirect("login")


@login_required
def home(request, pk=None):
    items = Task.objects.filter(owner=request.user)
    task = get_object_or_404(items, pk=pk) if pk else None
    form = TaskForm(request.POST if request.method == "POST" else None, instance=task)
    if request.method == "POST" and form.is_valid():
        item = form.save(commit=False)
        item.owner = request.user
        item.save()
        return redirect("home")
    q = request.GET.get("q", "")
    tasks = items.filter(title__icontains=q).order_by(
        "done", F("due").asc(nulls_last=True), "-pk"
    )
    return render(
        request,
        "myapp/home.html",
        dict(
            tasks=tasks,
            form=form,
            task=task,
            today=localdate(),
            q=q,
            completed=items.filter(done=True).count(),
            total=items.count(),
        ),
    )


@login_required
@require_POST
def change(request, pk):
    task = get_object_or_404(Task, pk=pk, owner=request.user)
    if request.POST.get("action") == "delete":
        task.delete()
    else:
        task.done = not task.done
        task.save(update_fields=["done"])
    return redirect("home")
