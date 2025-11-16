from django.db import models
from django.contrib.auth.models import AbstractUser, UserManager


class Company(models.Model):
    name = models.CharField(max_length=255)

    class Meta:
        verbose_name = "Company"
        verbose_name_plural = "Companies"

    def __str__(self):
        return self.name


class CustomUserManager(UserManager):
    def create_user(self, username, email=None, password=None, **extra_fields):
        if "company" not in extra_fields:
            raise ValueError("User must belong to a company.")
        if "role" not in extra_fields:
            extra_fields["role"] = "viewer"
        return super().create_user(username, email, password, **extra_fields)

    def create_superuser(self, username, email, password, **extra_fields):
        company_id = extra_fields.pop("company", None)
        if company_id is None:
            raise ValueError("Superuser must have a company.")

        try:
            extra_fields["company"] = Company.objects.get(id=company_id)
        except Company.DoesNotExist:
            raise ValueError("Invalid company ID.")

        extra_fields.setdefault("role", "admin")
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        return super().create_superuser(username, email, password, **extra_fields)


class CustomUser(AbstractUser):
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('operator', 'Operator'),
        ('viewer', 'Viewer'),
    ]
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)

    objects = CustomUserManager()

    REQUIRED_FIELDS = ['email', 'company', 'role']

    def __str__(self):
        return f"{self.username} ({self.company.name})"
