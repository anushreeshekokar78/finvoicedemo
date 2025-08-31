from rest_framework import serializers
from .models import Transaction, Category , Goal , VoiceNote , Account , Budget
def perform_create(self, serializer):
    serializer.save(user=self.request.user)
def create(self, validated_data):
    category_name = validated_data.pop("category", None)
    if category_name:
        category, _ = Category.objects.get_or_create(name=category_name)
        validated_data["category"] = category
    return super().create(validated_data)

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "emoji"]

class TransactionSerializer(serializers.ModelSerializer):
    # accept category by name in input (slug), return name in output
    category = serializers.SlugRelatedField(
        slug_field="name",
        queryset=Category.objects.all(),
        required=False,
        allow_null=True
    )
    goal = serializers.SlugRelatedField(
        slug_field="name",
        queryset=Goal.objects.all(),
        required=False,
        allow_null=True
    )
    user = serializers.ReadOnlyField(source="user.username")

    class Meta:
        model = Transaction
        fields = [
            "id","user","type","amount","merchant","note",
            "category","txn_time","source","raw_text","confidence","created_at"
        ]
        read_only_fields = ("id", "user", "created_at")
    def create(self, validated_data):
        # auto-create category if not found
        category_name = validated_data.pop("category", None)
        if category_name:
            category, _ = Category.objects.get_or_create(name=category_name)
            validated_data["category"] = category
        return super().create(validated_data)
    

class GoalSerializer(serializers.ModelSerializer):
    progress = serializers.SerializerMethodField()
    user = serializers.ReadOnlyField(source="user.username")

    class Meta:
        model = Goal
        fields = ["id", "name", "target_amount", "current_amount",
                  "target_date", "monthly_contribution", "progress"]
        read_only_fields = ("id", "current_amount", "progress")

    def get_progress(self, obj):
        return obj.progress()
    
class BudgetSerializer(serializers.ModelSerializer):
    category = serializers.SlugRelatedField(
        slug_field="name",
        queryset=Category.objects.all(),
        required=False,
        allow_null=True
    )
    user = serializers.ReadOnlyField(source="user.username")

    class Meta:
        model = Budget
        fields = ["id", "user", "category", "monthly_limit"]
        read_only_fields = ("id", "user")
class AccountSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source="user.username")

    class Meta:
        model = Account
        fields = ["id", "user", "name", "currency", "balance"]
        read_only_fields = ("id", "user", "balance")


