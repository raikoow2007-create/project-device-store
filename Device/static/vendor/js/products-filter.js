    document.addEventListener('DOMContentLoaded', function () {
    const openBtn = document.getElementById('open-filter');
    const modal = document.getElementById('filter-modal');
    const closeBtns = document.querySelectorAll('.filter-close');

    if (!openBtn || !modal) return;

    function openModal() {
        modal.classList.add('active');
        // prevent body scroll while modal open
        document.body.style.overflow = 'hidden';
        // focus first input inside modal if any
        const firstInput = modal.querySelector('input, button, select, textarea');
        if (firstInput) firstInput.focus();
    }

    function closeModal() {
        modal.classList.remove('active');
        document.body.style.overflow = '';
        openBtn.focus();
    }

    openBtn.addEventListener('click', function (e) {
        e.preventDefault();
        openModal();
    });

    closeBtns.forEach(btn => btn.addEventListener('click', closeModal));

    // close on overlay click
    modal.addEventListener('click', function (e) {
        if (e.target === modal) closeModal();
    });

    // close on Esc
    document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && modal.classList.contains('active')) closeModal();
    });
});
