from django.urls import path
from .views import *

app_name = 'account'
urlpatterns = [
    path('register/', UserRegisterView.as_view(), name='user-register'),
    path('login/', UserLoginView.as_view(), name='user-login'),
    path('logout/', UserLogoutView.as_view(), name='user-logout'),
    path('profile/<int:user_id>/', UserProfileView.as_view(), name='user-profile'),
    path('reset/', UserPasswordResetView.as_view(), name='reset-password'),
    path('reset/done/', UserPasswordResetDoneView.as_view(), name='reset-password-done'),
    path('confirm/<uidb64>/<token>/', UserPasswordResetConfirmView.as_view(), name='reset-password-confirm'),
    path('confirm/complete/', UserPasswordResetCompleteView.as_view(), name='reset-password-complete'),
    path('follow/<int:user_id>/', UserFollowView.as_view(), name='user-follow'),
    path('unfollow/<int:user_id>/', UserUnFollowView.as_view(), name='user-unfollow'),



]