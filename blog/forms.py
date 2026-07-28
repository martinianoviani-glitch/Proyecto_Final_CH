from django import forms
from .models import Post, Category


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["title", "category", "content", "image", "status"]
        widgets = {
            "content": forms.Textarea(attrs={"rows": 8, "class": "form-control"}),
        }

    def clean_title(self):
        title = self.cleaned_data.get("title", "").strip()
        if len(title) < 5:
            raise forms.ValidationError("El título debe tener al menos 5 caracteres.")
        return title

    def clean_content(self):
        content = self.cleaned_data.get("content", "").strip()
        if len(content) < 20:
            raise forms.ValidationError("El contenido debe tener al menos 20 caracteres.")
        return content
