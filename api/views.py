from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView, CreateAPIView
from .serializers import CarBrandSerializer, CarSerializer, CommentSerializer
from .models import CarBrand, Car, Comment
from .permissions import MyAuthenticatedOrRadOnly

from rest_framework.viewsets import ModelViewSet

class CarBrandViewSet(ModelViewSet):
    queryset = CarBrand.objects.all()
    serializer_class = CarBrandSerializer
    permission_classes = [permissions.IsAuthenticated]

class CarViewSet(ModelViewSet):
    queryset = Car.objects.all()
    serializer_class = CarSerializer

class CommentViewSet(ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer




# class CarBrandApiViews(ListCreateAPIView):
#     queryset = CarBrand.objects.all()
#     serializer_class = CarBrandSerializer
#     permission_classes = [MyAuthenticatedOrRadOnly]
#
# class CarBrandDetailView(RetrieveUpdateDestroyAPIView):
#     queryset = CarBrand.objects.all()
#     serializer_class = CarBrandSerializer
#
# class CarApiViews(ListCreateAPIView):
#     queryset = Car.objects.all()
#     serializer_class = CarSerializer
#
#     def get_queryset(self):
#         queryset = Car.objects.all()
#
#         brand_id = self.request.query_params.get('brand')
#         price = self.request.query_params.get('price')
#
#         if brand_id:
#             queryset = queryset.filter(brand_id=brand_id)
#
#         if price:
#             queryset = queryset.filter(price=price)
#
#         return queryset
#
# class CarDetailViews(RetrieveUpdateDestroyAPIView):
#     queryset = Car.objects.all()
#     serializer_class = CarSerializer
#
# class CommentApiViews(ListCreateAPIView):
#     queryset = Comment.objects.all()
#     serializer_class = CommentSerializer
#     permission_classes = [MyAuthenticatedOrRadOnly]
#
#     def perform_create(self, serializer):
#         serializer.validated_data["user"] = self.request.user
#         serializer.validated_data["car_id"] = self.kwargs.get("car_id")
#         serializer.save()
#
# class CommentDetailViews(RetrieveUpdateDestroyAPIView):
#     queryset = Comment.objects.all()
#     serializer_class = CommentSerializer
