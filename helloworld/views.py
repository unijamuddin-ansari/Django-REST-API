from rest_framework import viewsets, permissions, filters as drf_filters
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.pagination import PageNumberPagination
from .models import Post
from .serializers import PostSerializer
from .permissions import IsAuthor
from .filters import PostFilter




# Create your views here.

class PostPagination(PageNumberPagination):
    page_size = 5

class PostViewSet(viewsets.ModelViewSet):
    serializer_class = PostSerializer
    pagination_class = PostPagination
    permission_classes = [permissions.IsAuthenticated, IsAuthor]


    filter_backends = [DjangoFilterBackend, drf_filters.SearchFilter, drf_filters.OrderingFilter]
    filterset_class = PostFilter
    search_fields = ['title', 'content']
    ordering_fields = ['id']
    ordering = ['id']

def get_queryset(self):
    return Post.objects.filter(author=self.request.user)

def perform_create(self,serializer):
    serializer.save(author=self.request.user)