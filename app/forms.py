from django import forms
from app.models import *

class TopicMF(forms.ModelForm):
    class Meta():
        model=Topic
        fields='__all__'

    
class CountryMF(forms.ModelForm):
    class Meta():
        model=Country
        fields='__all__'