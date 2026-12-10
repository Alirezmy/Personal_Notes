from notes.servisses import get_queryset, perform_create
from notes.models import Note
from notes.permission import AuthenticatePermission
from notes.serializer import NoteSerializer
from notes.pagination import ResultsSetPagination
from rest_framework import generics
from rest_framework.permissions import IsAdminUser



class NoteListView(generics.ListAPIView):
    permission_classes = [AuthenticatePermission]
    serializer_class = NoteSerializer
    pagination_class = ResultsSetPagination
    queryset = Note.objects.all()
    get_queryset = get_queryset



class NoteCreateView(generics.CreateAPIView):
    permission_classes = [AuthenticatePermission]
    serializer_class = NoteSerializer
    pagination_class = ResultsSetPagination
    queryset = Note.objects.all()
    perform_create = perform_create



class NoteDetailView(generics.RetrieveAPIView):
    permission_classes = [AuthenticatePermission, IsAdminUser]
    serializer_class = NoteSerializer
    serializer_class = NoteSerializer
    pagination_class = ResultsSetPagination
    queryset = Note.objects.all()
    get_queryset = get_queryset



class NoteUpdateView(generics.UpdateAPIView):
    permission_classes = [AuthenticatePermission]
    serializer_class = NoteSerializer
    pagination_class = ResultsSetPagination
    queryset = Note.objects.all()
    get_queryset = get_queryset



class NoteDeleteView(generics.DestroyAPIView):
    permission_classes = [AuthenticatePermission]
    serializer_class = NoteSerializer
    pagination_class = ResultsSetPagination
    queryset = Note.objects.all()
