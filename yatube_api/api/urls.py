from django.urls import include, path
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.routers import DefaultRouter

from .views import PostViewsSet, GroupViewsSet, CommentViewsSet

router = DefaultRouter()
router.register('posts', PostViewsSet)
router.register('groups', GroupViewsSet)
router.register(
    r'posts/(?P<post_id>\d+)/comments', CommentViewsSet, basename='comments'
)

urlpatterns = [
    path('v1/api-token-auth/', obtain_auth_token),
    path('v1/', include(router.urls))
]
