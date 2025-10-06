from django.shortcuts import render, redirect
from signup_form.forms import SignupForm




def signup_view(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data.get('name')
            email = form.cleaned_data.get('email')
            return redirect('signup_success')
    else:
        form = SignupForm()

    return render(request, 'signup_form.html', {'form': form})

def signup_success(request):
    return render(request, 'signup_success.html')

