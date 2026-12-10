from django.urls import path
from notes.views import (NoteListView, NoteCreateView,
                         NoteDetailView,NoteUpdateView, NoteDeleteView)

urlpatterns = [
    path('list/', NoteListView.as_view()),
    path('create/', NoteCreateView.as_view()),
    path('detail/<int:pk>/', NoteDetailView.as_view()),
    path('update/<int:pk>/', NoteUpdateView.as_view()),
    path('delete/<int:pk>/', NoteDeleteView.as_view()),
]
