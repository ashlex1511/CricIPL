from django import forms
from .models import Player


class PlayerForm(forms.ModelForm):
    photo_file = forms.FileField(required=False, label='Player photo (optional)')

    class Meta:
        model = Player
        fields = ['name', 'role', 'nationality', 'jersey_number']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Enter player name'}),
            'nationality': forms.TextInput(attrs={'placeholder': 'Enter nationality'}),
            'jersey_number': forms.NumberInput(attrs={'placeholder': 'Optional jersey number', 'min': 1}),
        }

    def clean_photo_file(self):
        photo = self.cleaned_data.get('photo_file')
        if photo:
            allowed_extensions = {'.png', '.jpg', '.jpeg', '.webp'}
            from pathlib import Path
            if Path(photo.name).suffix.lower() not in allowed_extensions:
                raise forms.ValidationError('Upload a PNG, JPG, or WEBP image.')
            if photo.size > 5 * 1024 * 1024:
                raise forms.ValidationError('Image must be 5 MB or smaller.')
        return photo
