from django.db import models
from django.conf import settings


User = settings.AUTH_USER_MODEL

class Player(models.Model):
    user= models.OneToOneField(User, on_delete=models.CASCADE, related_name='player_profile')
    gamer_tag = models.CharField(max_length=100)
    

    def __str__(self):
        return self.gamer_tag

class Team(models.Model):
    name = models.CharField(max_length=100)
    created_by= models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.name
    
class TeamMember(models.Model):
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name="members")
    player = models.ForeignKey(Player, on_delete=models.CASCADE, related_name="players")
    is_captain = models.BooleanField(default=False)

    class Meta:
        unique_together = ("team", "player")

    def __str__(self):
        return f"{self.team} - {self.player}"