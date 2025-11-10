
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

class Command(BaseCommand):
    help = "Create seed admin user"
    def handle(self, *args, **kwargs):
        User = get_user_model()
        email = "admin@example.com"
        username = "admin@example.com"
        password = "Admin@12345"
        if not User.objects.filter(username=username).exists():
            u = User.objects.create_superuser(username=username, email=email, password=password, role="admin")
            self.stdout.write(self.style.SUCCESS("Admin created: admin@example.com / Admin@12345"))
        else:
            self.stdout.write(self.style.WARNING("Admin already exists"))
