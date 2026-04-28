from django.urls import path,include
from .views import RegisterView,LoginView,LogoutView,ProfileView,ChangePasswordView,PasswordResetRequestView,PasswordResetConfirmView
from rest_framework_simplejwt.views import TokenRefreshView
urlpatterns = [
    path("api/auth/register/",RegisterView.as_view()),
    path("api/auth/login/",LoginView.as_view()),
    path("api/auth/logout/",LogoutView.as_view()),
    path("api/auth/profile/",ProfileView.as_view()),
    path("api/auth/changepassword/",ChangePasswordView.as_view()),
    path("api/auth/passwordreset/",PasswordResetRequestView.as_view()),
    path("api/auth/passwordresetconfirm/",PasswordResetConfirmView.as_view()),
    path("api/auth/tokenrefresh/",TokenRefreshView.as_view()),

]