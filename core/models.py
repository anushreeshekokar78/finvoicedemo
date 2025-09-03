from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class Category(models.Model):
    name = models.CharField(max_length=50)   # Food, Travel, Bills, Income, Other
    emoji = models.CharField(max_length=4, blank=True, default="")
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.name} ({self.user.username})"


class Account(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=50, default="Wallet")
    currency = models.CharField(max_length=8, default="INR")
    balance = models.DecimalField(max_digits=12, decimal_places=2, default=0)


class Goal(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=80)
    target_amount = models.DecimalField(max_digits=12, decimal_places=2)
    target_date = models.DateField()
    monthly_contribution = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    current_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def progress(self):
        if self.target_amount > 0:
            return round((self.current_amount / self.target_amount) * 100, 2)
        return 0


class Transaction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    account = models.ForeignKey(Account, on_delete=models.SET_NULL, null=True, blank=True)
    type = models.CharField(max_length=10, choices=[("expense","expense"),("income","income")], default="expense")
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    merchant = models.CharField(max_length=120, blank=True)
    note = models.TextField(blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    goal = models.ForeignKey(Goal, on_delete=models.SET_NULL, null=True, blank=True)   # ✅ Added
    txn_time = models.DateTimeField()
    source = models.CharField(max_length=20, default="manual")  # voice/csv/manual
    raw_text = models.TextField(blank=True)
    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)
    goal = models.ForeignKey("Goal", on_delete=models.SET_NULL, null=True, blank=True, related_name="transactions")  # NEW
    created_at = models.DateTimeField(auto_now_add=True)
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # Auto-update goal if linked
        if self.goal and self.type == "income":
            self.goal.current_amount += self.amount
            self.goal.save()

# ✅ Signal to update Goal when Transaction is created
@receiver(post_save, sender=Transaction)
def update_goal_progress(sender, instance, created, **kwargs):
    if created and instance.goal:
        instance.goal.current_amount += instance.amount
        instance.goal.save()


class Budget(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True)
    monthly_limit = models.DecimalField(max_digits=12, decimal_places=2)


class VoiceNote(models.Model):
    audio_file = models.FileField(upload_to="voice_notes/")
    transcription = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"VoiceNote {self.id}"
