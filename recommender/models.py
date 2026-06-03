from django.db import models
from django.contrib.auth.models import User

# Create your models here.

# user details 
class UserProfile(models.Model):
  user = models.OneToOneField(User,on_delete=models.CASCADE)
  phone = models.BigIntegerField(max_length=15)

  def _str_(self):
    return self.user.get_full_name() or self.user.username
    

#user prediction record
class Prediction(models.Model):
  user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='predictions')
  N = models.FloatField()
  P = models.FloatField()
  K = models.FloatField()
  temperature = models.FloatField()
  humidity = models.FloatField()
  ph = models.FloatField()
  rainfall = models.FloatField()
  predicted_label = models.CharField(max_length=100)
  created_at = models.DateTimeField(auto_now_add=True)

  class Meta:
    ordering = ['-created_at']
  
  def _str_(self):
    return f"{self.user.username} -> {self.user.username}"