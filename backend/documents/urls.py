from rest_framework.routers import DefaultRouter
from .views import DocumentViewSet, TaskViewSet
router = DefaultRouter()
router.register("documents", DocumentViewSet)
router.register("tasks", TaskViewSet)
urlpatterns = router.urls
