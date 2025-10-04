
from django.db import models

class CVDocument(models.Model):
    name = models.CharField(max_length=100)
    file = models.FileField(upload_to='cvs/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    predicted_category = models.CharField(max_length=100, blank=True)
    cleaned_text = models.TextField(blank=True)
    
    def __str__(self):
        return self.name