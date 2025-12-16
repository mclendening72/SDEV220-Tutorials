from django import forms
from .models import Comment


class VoteForm(forms.Form):
    choice = forms.ChoiceField(widget=forms.RadioSelect)


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["text"]
