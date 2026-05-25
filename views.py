from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Q
from .models import Product, Category, Enquiry
from .forms import EnquiryForm

def home(request):
    featured_products = Product.objects.filter(is_featured=True, is_available=True)[:6]
    categories = Category.objects.all()
    context = {'featured_products': featured_products, 'categories': categories}
    return render(request, 'store/home.html', context)

def about(request):
    return render(request, 'store/about.html')

def products(request):
    all_products = Product.objects.filter(is_available=True)
    categories = Category.objects.all()
    category_slug = request.GET.get('category')
    search_query = request.GET.get('q', '')
    selected_category = None
    if category_slug:
        selected_category = get_object_or_404(Category, slug=category_slug)
        all_products = all_products.filter(category=selected_category)
    if search_query:
        all_products = all_products.filter(
            Q(name__icontains=search_query) | Q(short_description__icontains=search_query)
        )
    context = {
        'products': all_products,
        'categories': categories,
        'selected_category': selected_category,
        'search_query': search_query,
    }
    return render(request, 'store/products.html', context)

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_available=True)
    related_products = Product.objects.filter(category=product.category, is_available=True).exclude(id=product.id)[:4]
    if request.method == 'POST':
        form = EnquiryForm(request.POST)
        if form.is_valid():
            enquiry = form.save(commit=False)
            enquiry.product = product
            enquiry.save()
            messages.success(request, 'Your enquiry has been submitted! We will contact you shortly.')
            return redirect('product_detail', slug=slug)
    else:
        form = EnquiryForm(initial={'message': f'I am interested in {product.name}. Please provide pricing and availability.'})
    context = {'product': product, 'related_products': related_products, 'form': form}
    return render(request, 'store/product_detail.html', context)

def contact(request):
    if request.method == 'POST':
        form = EnquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you! We will get back to you within 24 hours.')
            return redirect('contact')
    else:
        form = EnquiryForm()
    return render(request, 'store/contact.html', {'form': form})
