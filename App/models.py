from django.db import models

# Create your models here.
class Song(models.Model):
    title = models.TextField(max_length=100)
    artist = models.TextField(max_length=100)
    image= models.ImageField()
    audio_file=models.FileField()
    audio_link=models.CharField(max_length=200,blank=True,null=True)
    lyrics=models.TextField(blank=True,null=True)
    duration=models.CharField()
    paginate_by=2



    def __str__(self):
        return f"{self.title} by {self.artist}"