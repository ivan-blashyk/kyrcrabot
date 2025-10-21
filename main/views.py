from django.shortcuts import render, get_object_or_404
from .models import Category,Product


def product_list(request, category_slug=None):
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)

    category = None
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)
    
    sort_field = request.GET.get('sort', 'name')  # по умолчанию сортируем по названию
    
    # Разрешенные поля для сортировки
    allowed_sorts = ['name', '-name', 'price', '-price']
    
    # Проверяем и применяем сортировку
    if sort_field in allowed_sorts:
        products = products.order_by(sort_field)
    else:
        # Если передан недопустимый параметр, используем сортировку по умолчанию
        products = products.order_by('name')
    
    return render(request, 'main/product/list.html', {
        'category': category,
        'categories': categories,
        'products': products,
        'current_sort': sort_field  # передаем текущую сортировку в шаблон
    })

def product_detail(request,id,slug):
    product = get_object_or_404(Product,id=id, slug = slug, available=True)
    related_products = Product.objects.filter(category=product.category,available=True).exclude(id=product.id)[:4]
    return render(request,'main/product/detail.html',{'product':product,
                                                      'related_products':related_products})
