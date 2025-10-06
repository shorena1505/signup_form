from django import forms

class SignupForm(forms.Form):
    name = forms.CharField(label='Full Name', max_length=100, required=True)
    email = forms.EmailField(
        label='Email Address',
        help_text='Enter your email address',
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control'}))
