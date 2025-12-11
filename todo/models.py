from django.db import models

class Todo(models.Model):
    title=models.CharField(max_length=256,verbose_name='title')
    description=models.TextField(verbose_name='discreption')
    created_at=models.DateTimeField(auto_now_add=True,verbose_name='created_at')
    update_at=models.DateTimeField(auto_now=True,verbose_name='update_at')
    
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name_plural='Vazifalar'
    
    
