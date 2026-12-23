from django import forms


class ContactForm(forms.Form):
    name = forms.CharField(
        max_length=120,
        widget=forms.TextInput(attrs={
            'class': 'field',
            'placeholder': 'Your name',
            'autocomplete': 'name',
        }),
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'field',
            'placeholder': 'you@example.com',
            'autocomplete': 'email',
        }),
    )
    subject = forms.CharField(
        max_length=200,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'field',
            'placeholder': 'What is this about?',
        }),
    )
    message = forms.CharField(
        min_length=10,
        max_length=5000,
        widget=forms.Textarea(attrs={
            'class': 'field field-area',
            'placeholder': 'Tell us about your manuscript, project, or question…',
            'rows': 6,
        }),
    )

    # Honeypot — hidden from humans, bots fill it.
    website = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'hp-field',
            'autocomplete': 'off',
            'tabindex': '-1',
            'aria-hidden': 'true',
            'title': 'Leave this field empty',
        }),
    )
