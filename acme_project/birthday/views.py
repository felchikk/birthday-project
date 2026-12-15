from django.shortcuts import render, get_object_or_404
from birthday.forms import BirthdayForm
from birthday.utils import calculate_birthday_countdown
from .models import Birthday
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from .forms import CongratulationForm

def birthday(request):
    form = BirthdayForm(request.POST or None)
    context = {"form": form}

    if form.is_valid():
        form.save()
        birthday_countdown = calculate_birthday_countdown(
            form.cleaned_data['birthday'],
        )

        context.update({"birthday_countdown": birthday_countdown})

    return render(request, 'birthday/birthday.html', context=context)


def birthday_list(request):
    birthdays = Birthday.objects.all()
    context = {'birthdays': birthdays}
    return render(request, 'birthday/birthday_list.html', context)


def edit_birthday(request, pk):
   
    instance = get_object_or_404(Birthday, pk=pk)
    form = BirthdayForm(request.POST or None, instance=instance)
    context = {'form': form}
    if form.is_valid():
        form.save()
        birthday_countdown = calculate_birthday_countdown(
            form.cleaned_data['birthday']
        )
        context.update({'birthday_countdown': birthday_countdown})
    return render(request, 'birthday/birthday.html', context)


@login_required
def add_comment(request, pk):
    birthday - get_object_or_404(Birthday, pk=pk)

