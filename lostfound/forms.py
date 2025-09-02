from django import forms
from .models import LostItem, FoundItem

# Form for Lost Item
class LostItemForm(forms.ModelForm):
    class Meta:
        model = LostItem
        fields = ['title', 'description', 'category', 'photo', 'reward']

# Form for Found Item
class FoundItemForm(forms.ModelForm):
    class Meta:
        model = FoundItem
        fields = ['name_of_finder', 'phone_number', 'email', 'title', 'description', 'category', 'photo']


# lostfound/forms.py
from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

# lostfound/forms.py
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class CustomSignupForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter college email'})
    )

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

    def clean_email(self):
        email = self.cleaned_data.get("email")
        if not email.endswith("@ggits.net"):
            raise forms.ValidationError("❌ Only @ggits.net emails are allowed.")
        return email
