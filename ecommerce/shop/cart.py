# shop/cart.py
from decimal import Decimal
from .models import Product

class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get('cart')
        if not cart:
            cart = self.session['cart'] = {}
        self.cart = cart

    def add(self, product_id, qty=1):
        pid = str(product_id)
        self.cart[pid] = self.cart.get(pid, 0) + int(qty)
        self.save()

    def remove(self, product_id):
        pid = str(product_id)
        if pid in self.cart:
            del self.cart[pid]
            self.save()

    def save(self):
        self.session.modified = True

    def clear(self):
        self.session['cart'] = {}
        self.save()

    def items(self):
        product_ids = self.cart.keys()
        products = Product.objects.filter(id__in=product_ids)
        for p in products:
            qty = self.cart.get(str(p.id), 0)
            yield {
                'product': p,
                'quantity': qty,
                'total_price': p.price * qty
            }

    def total(self):
        total = 0
        for it in self.items():
            total += it['total_price']
        return total
