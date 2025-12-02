from rest_framework import serializers
from .models import Blog, Comment

# this is a standard serialiser
class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'

# this is a nested serialiser
class BlogSerializer(serializers.ModelSerializer):
    # this is a usecase of the related name
    # all the comments will automatically be rendered inside their respective blogs during serialisation
    comments = CommentSerializer(many=True, read_only=True)
    class Meta:
        model = Blog
        fields = '__all__'