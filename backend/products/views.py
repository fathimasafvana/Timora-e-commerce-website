
from rest_framework import viewsets
from rest_framework.permissions import AllowAny

from .models import (
    Category,
    Brand,
    Collection,
    Product
)

from .serializers import (
    CategorySerializer,
    BrandSerializer,
    CollectionSerializer,
    ProductSerializer
)


# CATEGORY VIEW
class CategoryViewSet(viewsets.ReadOnlyModelViewSet):

    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]


# BRAND VIEW
class BrandViewSet(viewsets.ReadOnlyModelViewSet):

    queryset = Brand.objects.all()
    serializer_class = BrandSerializer
    permission_classes = [AllowAny]


# COLLECTION VIEW
class CollectionViewSet(viewsets.ReadOnlyModelViewSet):

    queryset = Collection.objects.all()
    serializer_class = CollectionSerializer
    permission_classes = [AllowAny]


# PRODUCT VIEW
class ProductViewSet(viewsets.ReadOnlyModelViewSet):

    queryset = Product.objects.select_related(
        'category',
        'brand'
    ).all()

    serializer_class = ProductSerializer
    permission_classes = [AllowAny]
