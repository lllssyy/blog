from django import forms

class PubBlogForm(forms.Form):
    content=forms.CharField(max_length=200,min_length=2)
    title=forms.CharField(min_length=2)
    category=forms.IntegerField()