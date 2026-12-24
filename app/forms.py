import re
import unicodedata

from django import forms

from .models import Contact


class ContactForm(forms.ModelForm):
    name = forms.CharField(min_length=2, max_length=100)
    subject = forms.CharField(min_length=3, max_length=250)
    message = forms.CharField(min_length=10, max_length=500, widget=forms.Textarea)

    class Meta:
        model = Contact
        fields = ["name", "email", "phone", "subject", "message"]

    def __init__(self, data=None, *args, **kwargs):
        if data is not None:
            data = data.copy()
            # Browsers count a line break as 1 character, but submit 2.
            data["message"] = data.get("message", "").replace("\r\n", "\n")
        super().__init__(data, *args, **kwargs)

    def clean_name(self):
        name = self.cleaned_data["name"]
        ok = all(c.isalpha() or unicodedata.category(c)[0] == "M" or c in " .'’-" for c in name)
        if not ok or not any(c.isalpha() for c in name):
            raise forms.ValidationError("Use letters, spaces, apostrophes, dots or hyphens only.")
        return name

    def clean_phone(self):
        phone = self.cleaned_data["phone"]
        if phone and not (re.fullmatch(r"\+?[0-9 ()-]+", phone) and 7 <= len(re.sub(r"[^0-9]", "", phone)) <= 15):
            raise forms.ValidationError("Enter a valid phone number with 7 to 15 digits.")
        return phone
