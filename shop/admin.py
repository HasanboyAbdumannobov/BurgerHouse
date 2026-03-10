from django.contrib import admin
from .models import Category, Product, Additional, ProductImage, Comment
from django.utils.safestring import mark_safe


admin.site.site_header = "BurgerHouse"
admin.site.site_title = "BurgerHouse"
admin.site.index_title = "AdminSahifasi"


class ProductImageInline(admin.StackedInline):
    model = ProductImage
    extra = 1
    # readonly_fields = ('image',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'additionals', 'preparation_time', 'category', 'get_image')
    list_editable = ('category',)
    list_filter = ('category',)
    list_display_links = ('name',)
    search_fields = ('name', 'description', 'category')
    inlines = [
        ProductImageInline
    ]
    prepopulated_fields = {'slug': ('name',)}
    
    
    
    def get_image(self, obj):
        images = ProductImage.objects.filter(product=obj)
        if images:
            product_image = images[0]
            return mark_safe(f'<img src="{product_image.image.url}" style="width: 150px;">')
        else:
            return "-"


admin.site.register(Category, Product, Additional, ProductImage, Comment)