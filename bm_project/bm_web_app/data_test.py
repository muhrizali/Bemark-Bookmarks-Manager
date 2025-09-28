from .models import AppUser, Collection, Bookmark, Tag
from django.contrib.auth.models import User

def create_app_users():
    user_names = ['user_a', 'user_b', 'user_c']
    user_first_names = ['User A', 'User B', 'User C']
    for username, first_name in list(zip(user_names, user_first_names)):
        user = User.objects.create_user(f'{username}', f'{username}@bmapp.com', f'{username}_password')
        user.first_name = first_name
        app_user = AppUser(user=user)
        app_user.save()

def list_app_users():
    app_users = AppUser.objects.all()
    [print(app_user) for app_user in app_users]


def data_test_main():
    create_app_users()
    # list_app_users()
