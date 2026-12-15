from django.db import models

class Creature(models.Model):
    name=models.CharField(max_length=255)

    def __str__(self):
        return self.name

class Friend(models.Model):
    creature=models.ForeignKey(Creature, on_delete=models.CASCADE,null=True, blank=True, related_name='friends')
    nickname=models.CharField(max_length=255)
    age=models.PositiveIntegerField (default=1)
    country=models.CharField(max_length=255)
    hobby=models.CharField(max_length=255)
    talent=models.CharField(max_length=255)
    loves=models.CharField(max_length=255)
    personality=models.CharField(max_length=255)
    picture=models.ImageField(upload_to='media/', null=True, blank=True)


    def __str__(self):
        return f'{self.nickname}'