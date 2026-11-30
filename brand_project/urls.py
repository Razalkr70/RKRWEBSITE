import os
from django.contrib import admin
from django.urls import path, include, re_path
from django.views.static import serve
from django.conf import settings
from django.http import HttpResponse

def spa_index_view(request):
    index_path = os.path.join(settings.BASE_DIR, 'dist', 'index.html')
    if os.path.exists(index_path):
        with open(index_path, 'r', encoding='utf-8') as f:
            return HttpResponse(f.read(), content_type='text/html')
    return HttpResponse(
        "<h1>Frontend build not found.</h1><p>Please run <code>npm run build</code> in the project directory.</p>",
        content_type='text/html',
        status=404
    )

urlpatterns = [
    # Django built-in admin moved to /django-admin/ to avoid conflicting with custom React Admin Portal
    path('django-admin/', admin.site.urls),
    path('api/', include('api.urls')),
    
    # Static build assets from dist/assets/
    re_path(
        r'^assets/(?P<path>.*)$',
        serve,
        {'document_root': os.path.join(settings.BASE_DIR, 'dist', 'assets')}
    ),
    
    # Root static files (images, icons, svgs, json) from dist/
    re_path(
        r'^(?P<path>[^/]+\.(?:png|jpg|jpeg|svg|ico|json|txt|webmanifest))$',
        serve,
        {'document_root': os.path.join(settings.BASE_DIR, 'dist')}
    ),
    
    # Catch-all: serves custom React Admin Portal (/admin), Dashboard (/dashboard), and Public Website
    re_path(r'^(?!django-admin|api|assets).*$', spa_index_view),
]
