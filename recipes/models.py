from django.db import models

class Recipe(models.Model):
    name = models.CharField(max_length=100)
    ingredients = models.TextField(
        help_text="Comma-separated ingredients (e.g. rice,onion,tomato)"
    )
    instructions = models.TextField()

    def ingredient_list(self):
        return [i.strip().lower() for i in self.ingredients.split(',')]

    def __str__(self):
        return self.name
