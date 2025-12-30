from .models import Category

def categories_processor(request):
    categories = Category.objects.all()[:10]
    return {'categories': categories}
