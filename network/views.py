from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter, SearchFilter
from rest_framework.permissions import IsAuthenticated
from .models import NetworkNode
from .serializers import NetworkNodeSerializer, NetworkNodeCreateUpdateSerializer
from .permissions import IsActiveStaff

class NetworkNodeViewSet(viewsets.ModelViewSet):
    queryset = NetworkNode.objects.select_related('supplier').prefetch_related('products').all()
    permission_classes = [IsAuthenticated, IsActiveStaff]
    filter_backends = [DjangoFilterBackend, OrderingFilter, SearchFilter]
    filterset_fields = ['country']
    search_fields = ['name', 'email', 'city', 'country']
    ordering_fields = ['country', 'city', 'name', 'created_at']

    def get_serializer_class(self):
        if self.action in ('create', 'update', 'partial_update'):
            return NetworkNodeCreateUpdateSerializer
        return NetworkNodeSerializer

