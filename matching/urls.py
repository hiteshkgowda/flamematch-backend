from django.urls import path
from .views import (
    DiscoverView, AllProfilesView, SwipeView, UndoSwipeView, MatchListView,
    LikedUsersView, SwipeStatsView, ReportUserView, ToggleIncognitoView,
    DateRequestListCreateView, DateRequestUpdateView,
)

urlpatterns = [
    path('discover/', DiscoverView.as_view(), name='discover'),
    path('all-profiles/', AllProfilesView.as_view(), name='all-profiles'),
    path('swipe/', SwipeView.as_view(), name='swipe'),
    path('undo/', UndoSwipeView.as_view(), name='undo'),
    path('matches/', MatchListView.as_view(), name='matches'),
    path('liked/', LikedUsersView.as_view(), name='liked'),
    path('stats/', SwipeStatsView.as_view(), name='stats'),
    path('report/', ReportUserView.as_view(), name='report'),
    path('incognito/', ToggleIncognitoView.as_view(), name='incognito'),
    path('matches/<int:match_id>/dates/', DateRequestListCreateView.as_view(), name='date-requests'),
    path('dates/<int:date_id>/update/', DateRequestUpdateView.as_view(), name='date-request-update'),
]
