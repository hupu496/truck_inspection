from django.db import models


class ParameterMaster(models.Model):
    CATEGORY_CHOICES = (
        ("OISD", "OISD Checklist"),
        ("GREEN", "Green Card Checklist"),
    )

    name = models.CharField(max_length=255)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    threshold = models.FloatField(default=0.65)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class ParameterReferenceImage(models.Model):
    parameter = models.ForeignKey(ParameterMaster, on_delete=models.CASCADE)
    image = models.ImageField(upload_to="reference_images/")


class Inspection(models.Model):
    truck_number = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    overall_status = models.CharField(max_length=20, null=True, blank=True)
    pdf_report = models.FileField(upload_to="reports/", null=True, blank=True)


class InspectionResult(models.Model):
    inspection = models.ForeignKey(Inspection, on_delete=models.CASCADE)
    parameter = models.ForeignKey(ParameterMaster, on_delete=models.CASCADE)
    captured_image = models.ImageField(upload_to="captured/")
    similarity_score = models.FloatField()
    status = models.CharField(max_length=20)
    remarks = models.TextField()