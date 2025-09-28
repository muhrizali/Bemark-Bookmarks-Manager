from django.db import models
from django.contrib.auth.models import User

# Customer Model
# [ONE] AppUser -> [MANY] Collection
# [ONE] AppUser -> [MANY] Bookmark
class AppUser(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="app_user")

    def __str__(self):
        return f"AppUser({self.user.username})"


# For storing bookmarks in collection
# [ONE] Collection -> [MANY] Bookmark
# [MANY] Collection -> [ONE] AppUser
# [ONE] Collection -> [MANY] Collection
class Collection(models.Model):
    name = models.CharField(max_length=30)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    # nest_level

    app_user = models.ForeignKey(AppUser, on_delete=models.CASCADE, related_name="collections")
    parent = models.ForeignKey("self", on_delete=models.CASCADE, blank=True, null=True, related_name="children")

    class Meta:
        ordering = ["created"]
        indexes = [
            models.Index(fields=["created"]),
        ]
    
    def __str__(self):
        return f"Collection({self.name})"


# Individual bookmark object
# [MANY] Bookmark -> [ONE] Collection
# [MANY] Bookmark -> [MANY] Tag
# [MANY] Bookmark -> [ONE] AppUser
class Bookmark(models.Model):
    name = models.CharField(max_length=100)
    url = models.URLField()
    note = models.TextField(blank=True, null=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    
    collection = models.ForeignKey(Collection, on_delete=models.CASCADE, blank=True, null=True, related_name="bookmarks")
    app_user = models.ForeignKey(AppUser, on_delete=models.CASCADE, related_name="bookmarks")

    class Meta:
        ordering = ["-created"]
        indexes = [
            models.Index(fields=["-created"]),
        ]

    def __str__(self):
        return f"Bookmark({self.url})"


# Tagging bookmarks
# [MANY] Tag -> [MANY] Bookmark
class Tag(models.Model):
    name = models.CharField(max_length=30)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    
    bookmarks = models.ManyToManyField(Bookmark, related_name="tags")

    class Meta:
        ordering = ["-created"]
        indexes = [
            models.Index(fields=["-created"]),
        ]
    
    def __str__(self):
        return f"Tag({self.name})"
