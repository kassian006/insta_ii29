from django.urls import path, include
from rest_framework import routers
from .views import (UserProfileViewSet, FollowViewSet, HashtagViewSet, PostViewSet, CommentViewSet, ContentViewSet,
                    PostLikeViewSet, CommentLikeViewSet, SavePostViewSet, SavePostItemViewSet, StoriaViewSet,
                    RegisterView, LogoutView, LoginView)

router = routers.DefaultRouter()
router.register('users', UserProfileViewSet, basename='user')
router.register('follows', FollowViewSet, basename='follow')
router.register('hashtags', HashtagViewSet, basename='hashtag')
router.register('posts', PostViewSet, basename='post')
router.register('comments', CommentViewSet, basename='comment')
router.register('contents', ContentViewSet, basename='content')
router.register('post_likes', PostLikeViewSet, basename='post_like')
router.register('comment_likes', CommentLikeViewSet, basename='comment_like')
router.register('save_posts', SavePostViewSet, basename='save_post')
router.register('save_posts_items', SavePostItemViewSet, basename='save_posts_item')
router.register('stories', StoriaViewSet, basename='storia')

urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]