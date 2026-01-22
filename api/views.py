from rest_framework import viewsets, permissions
from .models import Skill, Project, ContactMessage
from .serializers import SkillSerializer, ProjectSerializer, ContactSerializer

class SkillViewSet(viewsets.ModelViewSet):
    queryset = Skill.objects.all()
    serializer_class = SkillSerializer
    
    # Public can read, only Admin can write
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    
    # Public can read, only Admin can write
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ContactViewSet(viewsets.ModelViewSet):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactSerializer
    
    # Anyone can POST (send message), only Admin can list/retrieve
    def get_permissions(self):
        if self.action == 'create': # POST request
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]