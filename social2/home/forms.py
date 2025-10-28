from django.forms import ModelForm
from django import forms
from home.models import Post, Comment


class PostUpdateForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['body']

class PostCreateForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['body', 'title']

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['body']
        widgets = {
            'body': forms.Textarea(attrs={'placeholder':'write your comment'}),
        }

class CommentReplyForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['body']