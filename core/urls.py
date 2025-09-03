from rest_framework.routers import DefaultRouter
#from .views import TransactionViewSet, CategoryViewSet , voice_ingest ,analytics_summary , BudgetViewSet , GoalViewSet , AccountViewSet  ,AnalyticsViewSet
from django.urls import path  , include
from .views import (
    TransactionViewSet,
    CategoryViewSet,
    BudgetViewSet,
    GoalViewSet,
    AccountViewSet,
    AnalyticsViewSet,
    voice_ingest,
    transaction_summary
)
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
)
from rest_framework import permissions, status, viewsets
router = DefaultRouter()
router.register(r"transactions", TransactionViewSet, basename="transactions")
router.register(r"categories", CategoryViewSet, basename="categories")
router.register(r"budgets", BudgetViewSet, basename="budgets")
router.register(r"goals", GoalViewSet, basename="goals")
router.register(r"accounts", AccountViewSet, basename="accounts")

router.register(r"analytics", AnalyticsViewSet, basename="analytics")






urlpatterns = [
    path("token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    #path("token/verify/", TokenVerifyView.as_view(), name="token_verify"),
    path("", include(router.urls)),
    #path("api/", include(router.urls)),  
    path("voice/ingest/", voice_ingest, name="voice-ingest"),
    path("api/transactions/summary/", transaction_summary, name="transaction-summary"),
    #path("analytics/summary/", analytics_summary, name="analytics-summary"),
    #path("api/", include(router.urls)),   # ✅ prefix all APIs with /api/
    #path("", include(router.urls)),
    
]




# Now the API is accessible at /api/transactions/, /api/categories/, etc.
# Example: /api/transactions/ for TransactionViewSet
#          /api/categories/ for CategoryViewSet
#          /api/voice/ingest/ for voice_ingest function
#          /api/analytics/summary/ for analytics_summary function
#          /api/budgets/ for BudgetViewSet

# You can add more endpoints as needed
#          /api/goals/ for GoalViewSet
#          /api/accounts/ for AccountViewSet
#          /api/voice/ for VoiceNoteViewSet


# Make sure to include authentication URLs if needed
# urlpatterns += [path("api-auth/", include("rest_framework.urls"))]
# This will allow you to log in via the browsable API
# You can also add custom paths if you have other views
# For example:

# urlpatterns += [path("custom-path/", custom_view, name="custom-view")]
# This is just a basic structure; you can expand it based on your requirements.
# Remember to import any additional views or functions you create
# and add them to the urlpatterns list as needed.
# Also, ensure that your main project's urls.py includes this core.urls