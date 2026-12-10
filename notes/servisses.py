from notes.models import Note


def get_queryset(self):
    return Note.objects.filter(user=self.request.user)

def perform_create(self, serializer):
    serializer.save(user=self.request.user)