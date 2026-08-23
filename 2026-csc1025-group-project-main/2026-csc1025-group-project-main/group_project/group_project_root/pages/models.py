from django.db import models
import datetime

class Reference(models.Model):
    author = models.CharField(max_length=200)
    year = models.IntegerField()
    title = models.CharField(max_length=200)
    source = models.CharField(max_length=200)
    url = models.URLField(blank=True)

    def __str__(self):
        return f"{self.author}: {self.title}"
    
    class Meta:
        ordering = ['author']

class Page(models.Model):
    title = models.CharField(max_length=60)
    permalink = models.CharField(max_length=12, unique=True)
    update_date = models.DateTimeField('Last Updated')
    create_date = models.DateField('First Published', default = datetime.date.today)
    bodytext = models.TextField('Page Content', blank=True)
    references = models.ManyToManyField(
        Reference,
        blank=True
    )    
    def __str__(self):
        return self.title
