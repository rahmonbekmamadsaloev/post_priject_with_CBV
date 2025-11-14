from django.db import models
from accounts.models import CoustumUser

class Post (models.Model):
    title = models.CharField (max_length=100)
    content = models.TextField ()
    user = models.ForeignKey (CoustumUser , on_delete=models.CASCADE)
    create_add = models.DateTimeField (auto_now=True)

    def __str__(self):
        return self.title



