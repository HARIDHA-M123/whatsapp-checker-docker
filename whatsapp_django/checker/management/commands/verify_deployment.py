from django.core.management.base import BaseCommand
from django.conf import settings
import os

class Command(BaseCommand):
    help = 'Verify deployment configuration'

    def handle(self, *args, **options):
        self.stdout.write('Deployment Verification')
        self.stdout.write('====================')
        
        # Check if we're in a Render environment
        if os.environ.get('RENDER'):
            self.stdout.write('Environment: Render.com (Production)')
        else:
            self.stdout.write('Environment: Local Development')
            
        # Check Django settings
        self.stdout.write(f'DEBUG: {settings.DEBUG}')
        self.stdout.write(f'ALLOWED_HOSTS: {settings.ALLOWED_HOSTS}')
        
        # Check if required directories exist
        static_root = getattr(settings, 'STATIC_ROOT', None)
        if static_root and os.path.exists(static_root):
            self.stdout.write(f'Static files directory: OK ({static_root})')
        elif static_root:
            self.stdout.write(f'Static files directory: MISSING ({static_root})')
        else:
            self.stdout.write('Static files directory: Not configured')
            
        # Check if templates directory exists
        templates_dir = os.path.join(settings.BASE_DIR, 'templates')
        if os.path.exists(templates_dir):
            self.stdout.write(f'Templates directory: OK ({templates_dir})')
        else:
            self.stdout.write(f'Templates directory: MISSING ({templates_dir})')
            
        self.stdout.write('Verification complete.')