from django import forms
from .models import Destination


class DestinationForm(forms.ModelForm):
    class Meta:
        model = Destination
        fields = [
            "category",
            "name",
            "location",
            "description",
            "image",
            "ticket_price",
            "opening_hours",
        ]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 5}),
            "ticket_price": forms.NumberInput(attrs={"min": "0", "step": "0.01"}),
        }
