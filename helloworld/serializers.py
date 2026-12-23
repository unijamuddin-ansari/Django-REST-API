from rest_framework import serializers
from .models import Post


class PostSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source='author.username')

    class Meta:
        from helloworld.models import Post
        model = Post
        fields = ['id', 'title', 'content', 'created_on', 'author']