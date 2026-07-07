from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm


def signup_view(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)    
            return redirect('welcome')

    else:
        form = SignUpForm()

    return render(request, 'signup.html', {'form': form})



@login_required(login_url='login')
def welcome(request):

    count = request.session.get('count', 0)
    count += 1
    request.session['count'] = count

    return render(request, 'welcome.html', {
        'count': count
    })


# Logout
def logout_view(request):
    logout(request)
    return redirect('login')