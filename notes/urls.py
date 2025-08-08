from django.urls import path
from .views import (
    NoteListView, NoteDetailView, NoteCreateView, NoteUpdateView, NoteDeleteView,
    SignupView
)

urlpatterns = [
    path('', NoteListView.as_view(), name='note-list'),
    path('note/<int:pk>/', NoteDetailView.as_view(), name='note-detail'),
    path('note/add/', NoteCreateView.as_view(), name='note-add'),
    path('note/<int:pk>/edit/', NoteUpdateView.as_view(), name='note-edit'),
    path('note/<int:pk>/delete/', NoteDeleteView.as_view(), name='note-delete'),
    path('signup/', SignupView.as_view(), name='signup'),
]
