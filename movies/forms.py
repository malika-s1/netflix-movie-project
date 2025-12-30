from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Review, UserProfile

class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Добавляем CSS классы для полей
        for field_name in self.fields:
            self.fields[field_name].widget.attrs['class'] = 'form-control'
            if field_name in ['username', 'email']:
                self.fields[field_name].widget.attrs['placeholder'] = self.fields[field_name].label
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
            # Создаем профиль если его нет
            UserProfile.objects.get_or_create(user=user)
        return user

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'text']
        widgets = {
            'text': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
            'rating': forms.NumberInput(attrs={
                'min': 1, 
                'max': 10, 
                'class': 'form-control',
                'placeholder': 'Оценка от 1 до 10'
            })
        }

class ProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['avatar_url']  # Только avatar_url
        widgets = {
            'avatar_url': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://example.com/avatar.jpg'
            })
        }
