   document.addEventListener('DOMContentLoaded', () => {

        const cartDrawer = document.getElementById('cartDrawer');
        const cartOverlay = document.getElementById('cartOverlay');
        const closeCart = document.getElementById('closeCart');
        const addToCartBtn = document.querySelector('.btn.cart');

        if (!cartDrawer || !cartOverlay || !addToCartBtn || !closeCart) {
            console.error('Cart elements not found');
            return;
        }

        function openCart() {
            cartDrawer.classList.add('active');
            cartOverlay.classList.add('active');
        }

        function closeCartFn() {
            cartDrawer.classList.remove('active');
            cartOverlay.classList.remove('active');
        }

        addToCartBtn.addEventListener('click', openCart);
        closeCart.addEventListener('click', closeCartFn);
        cartOverlay.addEventListener('click', closeCartFn);
    });
    document.querySelectorAll('.pills').forEach(group => {
        group.addEventListener('click', e => {
            if (!e.target.classList.contains('pill')) return;
            group.querySelectorAll('.pill').forEach(p => p.classList.remove('active'));
            e.target.classList.add('active');
        });
        });

        document.querySelectorAll('.colors').forEach(group => {
        group.addEventListener('click', e => {
        const btn = e.target.closest('.color-thumb');
        if (!btn) return;
        group.querySelectorAll('.color-thumb')
             .forEach(c => c.classList.remove('active'));
        btn.classList.add('active');
        document.getElementById('colorLabel').textContent =
            'Color: ' + btn.dataset.color;
            });
        });

        const qtyEl = document.querySelector('.qty span');
        document.querySelector('.qty').addEventListener('click', e => {
        let qty = +qtyEl.textContent;
        if (e.target.textContent === '+' ) qty++;
        if (e.target.textContent === '-' && qty > 1) qty--;
        qtyEl.textContent = qty;
        });