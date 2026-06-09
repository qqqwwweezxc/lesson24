from django.db import models


class Server(models.Model):

    STATUS_CHOICES = (
        ("online", "Online"),
        ("offline", "Offline"),
    )

    name = models.CharField(max_length=100)

    ip_address = models.GenericIPAddressField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="online"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name


class Metric(models.Model):

    server = models.ForeignKey(
        Server,
        on_delete=models.CASCADE,
        related_name="metrics"
    )

    cpu_usage = models.FloatField()

    memory_usage = models.FloatField()

    load_average = models.FloatField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )