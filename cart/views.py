from django.shortcuts import render
from django.shortcuts import get_object_or_404, redirect
from movies.models import Movie
from .utils import (
    calculate_cart_total,
    initialize_carts,
    get_selected_cart_key,
    get_selected_cart,
    set_active_cart,
)
from .models import Order, Item
from django.contrib.auth.decorators import login_required


@login_required
def purchase(request):
    initialize_carts(request.session)
    cart_key = get_selected_cart_key(request)
    cart = get_selected_cart(request.session, cart_key)
    movie_ids = list(cart.keys())
    if movie_ids == []:
        return redirect("cart.index")
    movies_in_cart = Movie.objects.filter(id__in=movie_ids)
    cart_total = calculate_cart_total(cart, movies_in_cart)
    order = Order()
    order.user = request.user
    order.total = cart_total
    order.save()
    for movie in movies_in_cart:
        item = Item()
        item.movie = movie
        item.price = movie.price
        item.order = order
        item.quantity = cart[str(movie.id)]
        item.save()
    # Clear only the purchased cart
    request.session["carts"][cart_key] = {}
    request.session.modified = True
    template_data = {
        "title": "Purchase confirmation",
        "order_id": order.id,
        "cart_key": cart_key,
    }
    return render(request, "cart/purchase.html", {"template_data": template_data})


def index(request):
    initialize_carts(request.session)
    cart_key = get_selected_cart_key(request)
    set_active_cart(request.session, cart_key)
    cart = get_selected_cart(request.session, cart_key)

    cart_total = 0
    movies_in_cart = []
    movie_ids = list(cart.keys())
    if movie_ids != []:
        movies_in_cart = Movie.objects.filter(id__in=movie_ids)
        cart_total = calculate_cart_total(cart, movies_in_cart)

    template_data = {
        "title": "Cart",
        "movies_in_cart": movies_in_cart,
        "cart_total": cart_total,
        "cart_key": cart_key,
    }
    return render(request, "cart/index.html", {"template_data": template_data})


def add(request, id):
    get_object_or_404(Movie, id=id)
    initialize_carts(request.session)
    cart_key = get_selected_cart_key(request)
    set_active_cart(request.session, cart_key)
    cart = get_selected_cart(request.session, cart_key)
    quantity_str = request.POST.get("quantity", "1")
    try:
        quantity = max(1, min(10, int(quantity_str)))
    except ValueError:
        quantity = 1
    cart[str(id)] = quantity
    # persist back
    request.session["carts"][cart_key] = cart
    request.session.modified = True
    return redirect("cart.index")


def clear(request):
    initialize_carts(request.session)
    cart_key = get_selected_cart_key(request)
    request.session["carts"][cart_key] = {}
    request.session.modified = True
    return redirect("cart.index")
