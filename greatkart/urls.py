
from django.contrib import admin
from django.urls import path,include
from . import view
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', view.home, name='home'),
    path('store/', include('store.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# then this code:
# + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
# tells Django:
# “When someone visits a URL starting with /media/, serve the file from the media folder.”
 
 