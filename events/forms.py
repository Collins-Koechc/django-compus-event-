from django import forms
from .models import Event

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'venue', 'poster', 'capacity', 'tags']
        widgets = {'tags': forms.CheckboxSelectMultiple()}

    def clean_capacity(self):
        cap = self.cleaned_data['capacity']
        if cap < 1:
            raise forms.ValidationError("Event capacity must be at least 1 seat.")
        return cap
