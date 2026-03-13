from django.db import models

class Topic(models.Model):
    TopicID = models.AutoField(primary_key=True)
    TopicName = models.CharField(max_length=200)
    TopicDescription = models.TextField()
    TopicPublishingDate = models.DateField()

    def __str__(self):
        return self.TopicName


class Comment(models.Model):
    CommentNumber = models.AutoField(primary_key=True)
    CommenterName = models.CharField(max_length=100)
    CommentText = models.TextField()
    TopicID = models.ForeignKey(Topic, on_delete=models.CASCADE)

    def __str__(self):
        return self.CommenterName
