from django import template

register = template.Library()


@register.filter(name="get_quantity")
def get_cart_quantity(cart, movie_id):
    try:
        return cart[str(movie_id)]
    except Exception:
        return 0


@register.filter(name="get_dict")
def get_dict(d, key):
    """Safely get d[key] with defaults for templates."""
    if isinstance(d, dict):
        return d.get(str(key)) or d.get(key) or {}
    return {}
