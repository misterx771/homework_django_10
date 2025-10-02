from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=50)
    year = models.PositiveSmallIntegerField()
    email = models.EmailField(null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.name}"
    
class Book(models.Model):
    GENRE_CHOICES = [
        ["badiiy", "Badiiy"],
        ["fantastik", "Fantastik"],
        ["ilmiy", "Ilmiy"],
        ["romantik", "Romantik"],
        ["diniy", "Diniy"]
    ]
    title = models.CharField(max_length=150)
    desc = models.TextField(null=True, blank=True)
    year = models.PositiveSmallIntegerField()
    genre = models.CharField(max_length=50, choices=GENRE_CHOICES)
    price = models.PositiveBigIntegerField()
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    
    class Meta:
        ordering = ["title"]
        verbose_name_plural = "Book"
    
    def __str__(self):
        return f"{self.title}"