from django.conf import settings       # these are lines that add some bits from other files we
from django.db import models           #already have, so we dont have to copy and paste each time
from django.utils import timezone

# Create your models here.
#class: indicate we are defining an object
# Post: name of model
# models.Model: means that Post is a Django Modeltherefore, it must be saved in the database)
class Post (models.Model):          #This line defines our model(it is an object)
# defining properties
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE) #link to another model
    title = models.CharField(max_length=200)  #text with a limited number of characters
    text = models.TextField()
    created_date = models.DateTimeField(default=timezone.now)    
    published_date = models.DateTimeField(blank=True, null= True)

    #methods or commands below
    def publish(self):
        self.published_date = timezone.now()
        self.save()

    def __str__(self):
        return self.title