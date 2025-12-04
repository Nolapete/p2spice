from django.db.models import Q
from django.shortcuts import render
from oscar.apps.catalogue.models import Product


def search(request):
    """
    HTMX search endpoint - returns just the product grid
    """
    query = request.GET.get("search", "")
    if len(query) > 100:
        query = query[:100]
    products = Product.objects.filter(
        Q(title__icontains=query) | Q(description__icontains=query), is_public=True
    )[:9]

    return render(request, "landing/_product_grid.html", {"products": products})


def index(request):
    """
    Landing page showing featured products.
    """
    # Oscar uses 'title', not 'name'
    featured_product_titles = ["Geaux2", "Sunshine", "Creole Curry"]
    products = Product.objects.filter(
        Q(title__in=featured_product_titles)
        & Q(structure="standalone")
        & Q(is_public=True)
    )

    context = {
        "products": products,
    }
    return render(request, "landing/home.html", context)
