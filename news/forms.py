# from django import forms
# from .models import Article

# class ArticleForm(forms.ModelForm):
#     class Meta:
#         model = Article
#         fields = ["headline", "body", "category"]
from django import forms
from .models import Article

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ["headline", "body", "category"]
        widgets = {
            'headline': forms.TextInput(attrs={
                'class': 'border rounded w-full py-2 px-3 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Enter headline'
            }),
            'body': forms.Textarea(attrs={
                'class': 'border rounded w-full py-2 px-3 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Enter article body'
            }),
            'category': forms.Select(attrs={
                'class': 'border rounded w-full py-2 px-3 focus:outline-none focus:ring-2 focus:ring-blue-500',
            }),
        }
