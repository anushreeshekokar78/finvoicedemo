from django.shortcuts import render
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .models import Transaction, Category , VoiceNote , Goal ,Budget , Account 
from .serializers import TransactionSerializer, CategorySerializer , GoalSerializer , BudgetSerializer , AccountSerializer 
from django.db.models import Sum, Q
from .models import Transaction
from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend 
from rest_framework.permissions import IsAuthenticated
from django.db.models.functions import TruncMonth


import re

# ---------- CATEGORY ----------
class CategoryViewSet(viewsets.ModelViewSet):
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Only return categories for the logged-in user
        return Category.objects.filter(user=self.request.user).order_by("name")

    def perform_create(self, serializer):
        # Automatically assign category to the logged-in user
        serializer.save(user=self.request.user)
    




# ---------- TRANSACTION ----------
class TransactionViewSet(viewsets.ModelViewSet):
    queryset = Transaction.objects.all().order_by("-txn_time")
    serializer_class = TransactionSerializer
    permission_classes = [permissions.IsAuthenticated]
    #filter_backends = [DjangoFilterBackend]
    #filterset_fields = ["category__name", "type", "account"]


    def get_queryset(self):
        return Transaction.objects.filter(user=self.request.user).order_by("-txn_time")

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


# ---------- VOICE INGEST ----------
import whisper
whisper_model = whisper.load_model("base")
from rest_framework.decorators import action
    
# Create your views here.



import  tempfile


@api_view(["GET", "POST"])
@permission_classes([permissions.IsAuthenticated])
def voice_ingest(request):
    if request.method == "GET":
        return Response({"message": "Voice ingest endpoint ready"}, status=200)

    audio_file = request.FILES.get("file")
    if not audio_file:
        return Response({"error": "No audio file provided"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        # 1. Save audio file in DB
        voice_note = VoiceNote.objects.create(audio_file=audio_file)

        # 2. Save file temporarily for Whisper
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp_file:
            for chunk in audio_file.chunks():
                tmp_file.write(chunk)
            tmp_path = tmp_file.name

        # 3. Run Whisper transcription
        model = whisper.load_model("base")
        result = model.transcribe(tmp_path)
        text = result["text"]

        # 4. Update VoiceNote with transcription
        voice_note.transcription = text
        voice_note.save()

        # 5. Parse amount
        amount_match = re.search(r"(\d+)", text)
        amount = float(amount_match.group(1)) if amount_match else 0.0

        # 6. Find category
        category = None
        for cat in Category.objects.all():
            if cat.name.lower() in text.lower():
                category = cat
                break
        if not category:
            category = Category.objects.first()

        # 7. Create a transaction from the transcription
        txn = Transaction.objects.create(
            user=request.user,
            type="expense" if "spent" in text.lower() or "paid" in text.lower() else "income",
            amount=amount,
            merchant="VoiceEntry",
            note=text,
            category=category,
            source="voice",
            confidence=0.8
            
        )

        return Response({
            "voice_note_id": voice_note.id,
            "transcription": text,
            "transaction": TransactionSerializer(txn).data,
        }, status=status.HTTP_201_CREATED)

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
# ---------- ANALYTICS SUMMARY ----------
from django.db.models import Sum 


@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])
def analytics_summary(request):
    user = request.user

    income = Transaction.objects.filter(user=user, type="income").aggregate(total=Sum("amount"))["total"] or 0
    expense = Transaction.objects.filter(user=user, type="expense").aggregate(total=Sum("amount"))["total"] or 0

    # Net balance
    net = income - expense
    # Add budget status per category
    budgets = Budget.objects.filter(user=user).values("category__name", "monthly_limit")

    budget_status = []
    for b in budgets:
        spent = Transaction.objects.filter(
            user=user, type="expense", category__name=b["category__name"]
    ).aggregate(total=Sum("amount"))["total"] or 0

    budget_status.append({
        "category": b["category__name"],
        "limit": b["monthly_limit"],
        "spent": spent,
        "remaining": b["monthly_limit"] - spent
    })


    # Breakdown by category
    breakdown = (
        Transaction.objects.filter(user=user, type="expense", category__isnull=False)
        .values("category__name")
        .annotate(total=Sum("amount"))
    )

    return Response({
        "income": income,
        "expense": expense,
        "net": net,
        "breakdown": list(breakdown),
    })

    
# ---------- GOAL ----------



     
class GoalViewSet(viewsets.ModelViewSet):
    queryset = Goal.objects.all()
    serializer_class = GoalSerializer

    permission_classes = [permissions.IsAuthenticated]
    #filter_backends = [DjangoFilterBackend]
    #filterset_fields = ["name", "target_date"]
    #def get_queryset(self):
        #return Goal.objects.filter(user=self.request.user).order_by("target_date")
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

# ---------- BUDGET ----------
class BudgetViewSet(viewsets.ModelViewSet):
    queryset = Budget.objects.all()
    serializer_class = BudgetSerializer

    permission_classes = [permissions.IsAuthenticated]
    #filter_backends = [DjangoFilterBackend]
    #filterset_fields = ["category"]

    #def get_queryset(self):
        #return Budget.objects.filter(user=self.request.user).order_by("category__name")
    def perform_create(self, serializer):
        serializer.save(user=self.request.user) 

class AccountViewSet(viewsets.ModelViewSet):
    queryset = Account.objects.all()
    serializer_class = AccountSerializer

    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["name", "currency"]
    def get_queryset(self):
        return Account.objects.filter(user=self.request.user).order_by("name")
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
class AnalyticsViewSet(viewsets.ViewSet):
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=False, methods=["get"])
    def summary(self, request):
        user = request.user

        income = Transaction.objects.filter(user=user, type="income").aggregate(total=Sum("amount"))["total"] or 0
        expense = Transaction.objects.filter(user=user, type="expense").aggregate(total=Sum("amount"))["total"] or 0

        # Net balance
        net = income - expense

        # Breakdown by category
        breakdown = (
            Transaction.objects.filter(user=user, type="expense", category__isnull=False)
            .values("category__name")
            .annotate(total=Sum("amount"))
        )

        return Response({
            "income": income,
            "expense": expense,
            "net": net,
            "breakdown": list(breakdown),
        }) 
    

    # ---------- DETAILED TRANSACTION SUMMARY ----------
    
@api_view(["GET", "POST"])

@permission_classes([permissions.IsAuthenticated])
def transaction_summary(request):
    user = request.user  # ✅ fix: use request.user

    # 1. Overall Totals
    totals = Transaction.objects.filter(user=user).aggregate(
        total_income=Sum("amount", filter=Q(type="income")),
        total_expense=Sum("amount", filter=Q(type="expense")),
    )
    balance = (totals["total_income"] or 0) - (totals["total_expense"] or 0)

    # 2. Monthly Breakdown
    monthly = (
        Transaction.objects.filter(user=user)
        .annotate(month=TruncMonth("date"))
        .values("month", "type")
        .annotate(total=Sum("amount"))
        .order_by("month")
    )

    monthly_data = {}
    for entry in monthly:
        month_str = entry["month"].strftime("%Y-%m")
        if month_str not in monthly_data:
            monthly_data[month_str] = {"income": 0, "expense": 0}
        monthly_data[month_str][entry["type"]] = float(entry["total"])

    # 3. Category Breakdown (split income/expense)
    category_data = (
        Transaction.objects.filter(user=user)
        .values("category__name", "type")
        .annotate(total=Sum("amount"))
        .order_by("category__name")
    )

    categories = {}
    for entry in category_data:
        cat = entry["category__name"] or "Uncategorized"
        if cat not in categories:
            categories[cat] = {"income": 0, "expense": 0}
        categories[cat][entry["type"]] = float(entry["total"])

    # 4. Trend Data (cumulative balance over time)
    transactions = (
        Transaction.objects.filter(user=user)
        .order_by("date")
        .values("date", "type", "amount")
    )

    trend_data = []
    running_balance = 0
    for tx in transactions:
        if tx["type"] == "income":
            running_balance += tx["amount"]
        else:
            running_balance -= tx["amount"]
        trend_data.append(
            {"date": tx["date"].strftime("%Y-%m-%d"), "balance": running_balance}
        )

    # ✅ Final response
    return Response(
        {
            "totals": {
                "income": float(totals["total_income"] or 0),
                "expense": float(totals["total_expense"] or 0),
                "balance": float(balance),
            },
            "monthly": monthly_data,
            "categories": categories,
            "trend": trend_data,
        },
        status=status.HTTP_200_OK,
    )