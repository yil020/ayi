from django.db import models
from django.contrib.auth.models import User
from cryptography.fernet import Fernet
from django.conf import settings
import base64

# Get or create encryption key
if not hasattr(settings, 'ENCRYPTION_KEY'):
    key = Fernet.generate_key()
    setattr(settings, 'ENCRYPTION_KEY', key)
else:
    key = settings.ENCRYPTION_KEY

cipher = Fernet(key)

class EncryptedField(models.CharField):
    """Custom CharField that encrypts data before storing"""
    
    def get_prep_value(self, value):
        if value is None or value == '':
            return value
        # Encrypt the value
        encrypted = cipher.encrypt(value.encode())
        return encrypted.decode()
    
    def from_db_value(self, value, expression, connection):
        if value is None or value == '':
            return value
        # Decrypt the value
        try:
            decrypted = cipher.decrypt(value.encode())
            return decrypted.decode()
        except:
            return value
    
    def to_python(self, value):
        if value is None or value == '':
            return value
        if isinstance(value, bytes):
            try:
                decrypted = cipher.decrypt(value)
                return decrypted.decode()
            except:
                return value
        return value

class EmployeeRecord(models.Model):
    employee_name = models.CharField(max_length=255)
    department = models.CharField(max_length=255)
    bank_account_number = EncryptedField(max_length=500)
    annual_salary = EncryptedField(max_length=500)
    added_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.employee_name} ({self.department})"
    
    class Meta:
        ordering = ['-created_at']




