from django.db import models

class Lead(models.Model):
    id = models.CharField(max_length=100, primary_key=True)
    name = models.CharField(max_length=255, blank=True, null=True)
    company = models.CharField(max_length=255, blank=True, null=True)
    status = models.CharField(max_length=100, blank=True, null=True)
    value = models.FloatField(default=0.0, blank=True, null=True)

    class Meta:
        db_table = 'leads'

    def __str__(self):
        return f"{self.name or 'Lead'} ({self.company or 'N/A'})"

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'company': self.company,
            'status': self.status,
            'value': self.value,
        }

class Project(models.Model):
    id = models.CharField(max_length=100, primary_key=True)
    name = models.CharField(max_length=255, blank=True, null=True)
    client_name = models.CharField(max_length=255, blank=True, null=True)
    status = models.CharField(max_length=100, blank=True, null=True)
    progress = models.IntegerField(default=0, blank=True, null=True)

    class Meta:
        db_table = 'projects'

    def __str__(self):
        return f"{self.name or 'Project'} - {self.client_name or 'N/A'}"

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'client_name': self.client_name,
            'status': self.status,
            'progress': self.progress,
        }

class Invoice(models.Model):
    id = models.CharField(max_length=100, primary_key=True)
    invoice_id = models.CharField(max_length=100, blank=True, null=True)
    client_id = models.CharField(max_length=100, blank=True, null=True)
    status = models.CharField(max_length=100, blank=True, null=True)
    total = models.FloatField(default=0.0, blank=True, null=True)

    class Meta:
        db_table = 'invoices'

    def __str__(self):
        return f"Invoice {self.invoice_id or self.id} (${self.total})"

    def to_dict(self):
        return {
            'id': self.id,
            'invoice_id': self.invoice_id,
            'client_id': self.client_id,
            'status': self.status,
            'total': self.total,
        }

class Schedule(models.Model):
    id = models.AutoField(primary_key=True)
    type = models.CharField(max_length=100)
    frequency = models.CharField(max_length=100)
    email = models.CharField(max_length=255)
    last_sent = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        db_table = 'schedules'

    def __str__(self):
        return f"{self.type} ({self.frequency}) -> {self.email}"

    def to_dict(self):
        return {
            'id': self.id,
            'type': self.type,
            'frequency': self.frequency,
            'email': self.email,
            'last_sent': self.last_sent,
        }
