from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.contrib.auth.forms import PasswordResetForm, SetPasswordForm

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True, label='email',   widget=forms.EmailInput(attrs={'class': 'form-control'}))
    
    
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')
        widgets = { 'username': forms.TextInput(attrs={'class': 'form-control'}),}
    
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise ValidationError('Аккаунт с такой почтой уже используется !')
        return email
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({'class':'form-control'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control'})        
    

class CustomAuthenticationForm(AuthenticationForm):
    username = forms.CharField(label='Имя пользователя или Email',widget=forms.TextInput(attrs={'class': 'form-control'}))
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput(attrs={'class': 'form-control'}))
    
    
    def clean_username(self):
        username = self.cleaned_data.get('username')
        if '@' in username:
            try:
                user = User.objects.get(email=username)
                return user.username
            except:
                raise ValidationError(f'Пользователя с почтой {username} не существует')
            

class CustomPasswordResetForm(PasswordResetForm):
    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'your@email.com'
        })
    )

class CustomSetPasswordForm(SetPasswordForm):
    new_password1 = forms.CharField(
        label='Новый пароль',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Введите новый пароль'
        })
    )
    new_password2 = forms.CharField(
        label='Подтверждение пароля',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Повторите новый пароль'
        })
    )
    

# from django import forms
# from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
# from django.contrib.auth.models import User
# from django.core.exceptions import ValidationError

# class CustomUserCreationForm(UserCreationForm):
#     email = forms.EmailField(
#         required=True,
#         label='Email',
#         widget=forms.EmailInput(attrs={
#             'class': 'form-control',
#             'placeholder': 'your@email.com'
#         })
#     )
    
#     class Meta:
#         model = User
#         fields = ('username', 'email', 'password1', 'password2')
#         widgets = {
#             'username': forms.TextInput(attrs={
#                 'class': 'form-control',
#                 'placeholder': 'Введите имя пользователя'
#             }),
#         }
    
#     def clean_email(self):
#         email = self.cleaned_data.get('email')
#         if User.objects.filter(email=email).exists():
#             raise ValidationError("Пользователь с таким email уже существует")
#         return email
    
#     def __init__(self, *args, **kwargs):
#         super().__init__(*args, **kwargs)
#         self.fields['password1'].widget.attrs.update({
#             'class': 'form-control',
#             'placeholder': 'Введите пароль'
#         })
#         self.fields['password2'].widget.attrs.update({
#             'class': 'form-control', 
#             'placeholder': 'Повторите пароль'
#         })

# class CustomAuthenticationForm(AuthenticationForm):
#     username = forms.CharField(
#         label='Имя пользователя или Email',
#         widget=forms.TextInput(attrs={
#             'class': 'form-control',
#             'placeholder': 'username или your@email.com'
#         })
#     )
#     password = forms.CharField(
#         label='Пароль',
#         widget=forms.PasswordInput(attrs={
#             'class': 'form-control',
#             'placeholder': 'Введите пароль'
#         })
#     )
    
#     def clean_username(self):
#         username = self.cleaned_data.get('username')
#         if '@' in username:
#             try:
#                 user = User.objects.get(email=username)
#                 return user.username
#             except User.DoesNotExist:
#                 raise ValidationError("Пользователь с таким email не найден")
#         return username