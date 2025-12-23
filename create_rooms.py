import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from booking.models import Room

rooms = ["101", "102", "103", "201", "202"]
for room_num in rooms:
    room, created = Room.objects.get_or_create(number=room_num)
    if created:
        print(f" Создана аудитория {room_num}")
    else:
        print(f"ℹ Аудитория {room_num} уже существует")

