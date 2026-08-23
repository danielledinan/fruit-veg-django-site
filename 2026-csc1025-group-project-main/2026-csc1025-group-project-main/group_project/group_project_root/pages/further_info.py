from django import forms

class FurtherInfoForm(forms.Form):
    your_name = forms.CharField(max_length=100, label='Your name')
    email = forms.EmailField(required=False, label='Your e-mail address')
    topic = forms.CharField(max_length=100)
    message = forms.CharField(widget=forms.Textarea)