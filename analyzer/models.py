from django.db import models

class Log(models.Model):
    ip_address = models.CharField(max_length=50)
    username = models.CharField(max_length=100)
    status = models.CharField(max_length=10)
    timestamp = models.DateTimeField()
    is_blocked = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.username} - {self.ip_address} - {self.status}"