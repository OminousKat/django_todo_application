
from django import forms
from django.core.exceptions import ValidationError
from .models import Todo


class TodoForm(forms.ModelForm):

    class Meta:
        model = Todo
        fields = ['title', 'description', 'completed']

        labels = {
            'title': 'Task Title',
            'description': 'Task Description',
            'completed': 'Completed',
        }

        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Enter your task title',
            }),
            'description': forms.Textarea(attrs={
                'placeholder': 'Enter a description (optional)',
                'rows': 4,
            }),
        }

    def clean_title(self):
        title = self.cleaned_data.get('title', '').strip()

        if not title:
            raise ValidationError(
                'Task title cannot be empty or contain only spaces.'
            )

        return title
