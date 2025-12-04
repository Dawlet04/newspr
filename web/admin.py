from django.contrib import admin
from .models import News,Categories,Images,Comments

admin.site.register(News)
admin.site.register(Categories)
admin.site.register(Comments)
admin.site.register(Images)

class AdminNews(admin.ModelAdmin):
                    list_display= ['title','published_date','categories']
                    search_fields = ['title','categories']
                    list_filter = ['published_date','categories']

admin.site.register(News,AdminNews)
