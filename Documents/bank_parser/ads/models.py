from django.db import models

class Ad(models.Model):
    bank = models.CharField(max_length=100)
    text = models.TextField()
    url = models.URLField()
    hash = models.CharField(max_length=255)
    status = models.CharField(max_length=20)


    html = models.TextField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.bank} - {self.status}"

class AdHistory(models.Model):
    bank = models.CharField(max_length=100)
    text = models.TextField()
    url = models.URLField()

    status = models.CharField(max_length=20)  # NEW / UPDATED / DELETED

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.bank} - {self.status}"