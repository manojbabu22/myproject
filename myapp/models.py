from django.db import models

class WebsiteContent(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=255, blank=True)
    description = models.TextField()
    photo = models.ImageField(upload_to='website/')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Website Content'
        verbose_name_plural = 'Website Contents'

    def __str__(self):
        return self.title
