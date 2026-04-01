from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.conf import settings
from .models import Player

User = settings.AUTH_USER_MODEL

@receiver(post_save, sender=User)
def create_player_profile(sender, instance, created, **kwargs):
    if created:
        Player.objects.create(user=instance, gamer_tag=instance.username)


@receiver(post_save, sender=Player)
def set_user_as_player(sender, instance, created, **kwargs):
    if created:
        user = instance.user
        if not user.is_player:
            user.is_player = True
            user.save()


@receiver(post_delete, sender=Player)
def unset_user_player(sender, instance, **kwargs):
    user = instance.user
    user.is_player = False
    user.save()