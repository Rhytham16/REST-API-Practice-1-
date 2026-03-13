from rest_framework import serializers
from .models import Blog, Comment   


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'

# generating nested serializers for the Blog model to include the related comments when fetching blog data.
class BlogSerializer(serializers.ModelSerializer):
    comments = CommentSerializer(many=True, read_only=True)
    class Meta:
        model = Blog
        fields = '__all__'