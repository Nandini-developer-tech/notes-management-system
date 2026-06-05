from django.shortcuts import render, redirect
from .models import Note

def home(request):
    notes = Note.objects.all()
    return render(request, 'notess/home.html', {'notes': notes})


def add_note(request):
    if request.method == "POST":
        title = request.POST['title']
        content = request.POST['content']

        Note.objects.create(
            title=title,
            content=content
        )

        return redirect('/')

    return render(request, 'notess/add_notes.html')


def delete_note(request, id):
    note = Note.objects.get(id=id)
    note.delete()

    return redirect('/')