from django.urls import re_path
from . import user


websocket_urlpatterns = [
    re_path('ws/chat/(?P<room_name>\w+)/$', user.ChatConsumer.as_asgi()),
]


