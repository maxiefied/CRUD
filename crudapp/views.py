from django.shortcuts import render, redirect, get_object_or_404
from .models import User
from .forms import UserForm


# List all users
def user_list(request):
    records = User.objects.all()
    return render(request, 'Listingpage.html', {'records': records})


# Add a new user
def AddUser(request):
    form = UserForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect('/')

    return render(request, 'Add.html', {'form': form})


# Edit user — FIXED: id parameter MUST be here
def EditUser(request, id):
    one_rec = get_object_or_404(User, pk=id)

    form = UserForm(request.POST or None, request.FILES or None, instance=one_rec)
    if form.is_valid():
        form.save()
        return redirect('/')

    return render(request, 'Edit.html', {'form': form})


# Delete user — FIXED: id parameter MUST be here
def DeleteUser(request, id):
    one_rec = get_object_or_404(User, pk=id)

    if request.method == 'POST':
        one_rec.delete()
        return redirect('/')

    return render(request, 'Delete.html', {'user': one_rec})


# View user details — FIXED: id parameter MUST be here
def ViewUser(request, id):
    one_rec = get_object_or_404(User, pk=id)
    return render(request, 'View.html', {'user': one_rec})
