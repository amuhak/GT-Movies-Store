def calculate_cart_total(cart, movies_in_cart):
    total = 0
    for movie in movies_in_cart:
        quantity = cart[str(movie.id)]
        total += movie.price * int(quantity)
    return total


def _default_carts():
    """Return a dict with three empty carts."""
    return {"cart1": {}, "cart2": {}, "cart3": {}}


def initialize_carts(session):
    """Ensure the session has a multi-cart structure.

    Backwards compatible: if a legacy single 'cart' exists, migrate it to 'cart1'.
    """
    # Migrate legacy single cart to cart1 if present
    if "carts" not in session:
        session["carts"] = _default_carts()
    if "cart" in session and isinstance(session["cart"], dict):
        # Move legacy cart contents into cart1 only if cart1 currently empty
        if not session["carts"].get("cart1"):
            session["carts"]["cart1"] = session["cart"].copy()
        del session["cart"]
    # Ensure active cart exists
    if session.get("active_cart") not in ("cart1", "cart2", "cart3"):
        session["active_cart"] = "cart1"


def normalize_cart_key(cart_key):
    """Validate and normalize a provided cart key.

    Accept values like 'cart1', 'cart2', 'cart3', or '1'/'2'/'3'.
    Returns a valid key or None if invalid.
    """
    if cart_key is None:
        return None
    cart_key = str(cart_key).strip().lower()
    if cart_key in ("cart1", "cart2", "cart3"):
        return cart_key
    if cart_key in ("1", "2", "3"):
        return f"cart{cart_key}"
    return None


def get_selected_cart_key(request):
    """Determine the selected cart key from request (GET/POST) or session."""
    initialize_carts(request.session)
    # Prefer explicit query/form parameter
    cart_key = (
        request.GET.get("cart")
        or request.POST.get("cart")
        or request.GET.get("which_cart")
        or request.POST.get("which_cart")
    )
    cart_key = normalize_cart_key(cart_key)
    if cart_key is None:
        return request.session.get("active_cart", "cart1")
    return cart_key


def get_selected_cart(session, cart_key):
    """Return the dict for the selected cart, ensuring it exists."""
    initialize_carts(session)
    key = normalize_cart_key(cart_key) or session.get("active_cart", "cart1")
    # Ensure the cart key exists
    if key not in session["carts"]:
        session["carts"][key] = {}
    return session["carts"][key]


def set_active_cart(session, cart_key):
    """Set the active cart key in session if valid."""
    key = normalize_cart_key(cart_key)
    if key in ("cart1", "cart2", "cart3"):
        session["active_cart"] = key
        # Ensure carts container exists
        initialize_carts(session)
