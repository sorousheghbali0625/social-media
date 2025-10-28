from django.urls import path
from .views import *

app_name = 'home'
urlpatterns = [
    path('home/', HomeView.as_view(), name='home'),
    path('post/detail/<int:post_id>/<slug:post_slug>', PostDetailView.as_view(), name='post-detail'),
    path('post/delete/<int:post_id>/', PostDeleteView.as_view(), name='post-delete'),
    path('post/update/<int:post_id>/', PostUpdateView.as_view(), name='post-update'),
    path('post/create/', PostCreateView.as_view(), name='post-create'),
    path('reply/<int:post_id>/<int:comment_id>', CommentReplyView.as_view(), name='comment-reply'),
    path('like/<int:post_id>/', PostLikeView.as_view(), name='post-like'),


]