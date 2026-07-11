// Global JavaScript Logic for BAM Chandler Redesign

document.addEventListener('DOMContentLoaded', () => {
    // Initialize Animate On Scroll (AOS)
    if (typeof AOS !== 'undefined') {
        AOS.init({
            duration: 800,
            easing: 'ease-out-cubic',
            once: true,
            offset: 50,
        });
    }

    // Mobile Navigation Logic
    const mobileMenuBtn = document.getElementById('mobile-menu-btn');
    const mobileDrawer = document.getElementById('mobile-drawer');
    const closeDrawerBtn = document.getElementById('close-drawer-btn');
    const drawerContainer = mobileDrawer ? mobileDrawer.querySelector('.drawer-content') : null;

    if (mobileMenuBtn && mobileDrawer && closeDrawerBtn && drawerContainer) {
        mobileMenuBtn.addEventListener('click', () => {
            mobileDrawer.classList.remove('hidden');
            setTimeout(() => {
                drawerContainer.classList.remove('translate-x-full');
            }, 10);
        });

        const closeDrawer = () => {
            if (drawerContainer) drawerContainer.classList.add('translate-x-full');
            setTimeout(() => {
                mobileDrawer.classList.add('hidden');
            }, 300);
        };

        closeDrawerBtn.addEventListener('click', closeDrawer);
        
        mobileDrawer.addEventListener('click', (e) => {
            if (e.target === mobileDrawer) closeDrawer();
        });
        
        mobileDrawer.querySelectorAll('a').forEach(link => {
            link.addEventListener('click', closeDrawer);
        });
    }

    // Modal Logic
    const quoteModal = document.getElementById('quote-modal');
    const emergencyModal = document.getElementById('emergency-modal');

    document.querySelectorAll('.btn-quote').forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            if (quoteModal) {
                quoteModal.classList.remove('hidden');
                document.getElementById('quote-form')?.classList.remove('hidden');
                document.getElementById('quote-success')?.classList.add('hidden');
            }
        });
    });

    document.querySelectorAll('.btn-emergency').forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            if (emergencyModal) {
                emergencyModal.classList.remove('hidden');
                document.getElementById('emergency-form')?.classList.remove('hidden');
                document.getElementById('emergency-success')?.classList.add('hidden');
            }
        });
    });

    document.querySelectorAll('.close-modal-btn').forEach(btn => {
        btn.addEventListener('click', closeModals);
    });

    window.addEventListener('click', (e) => {
        if (e.target === quoteModal || e.target === emergencyModal) {
            closeModals();
        }
    });

    function closeModals() {
        if (quoteModal) quoteModal.classList.add('hidden');
        if (emergencyModal) emergencyModal.classList.add('hidden');
    }

    // Modal forms submission handling
    const quoteForm = document.getElementById('quote-form');
    if (quoteForm) {
        quoteForm.addEventListener('submit', (e) => {
            e.preventDefault();
            quoteForm.classList.add('hidden');
            document.getElementById('quote-success')?.classList.remove('hidden');
        });
    }

    const emergencyForm = document.getElementById('emergency-form');
    if (emergencyForm) {
        emergencyForm.addEventListener('submit', (e) => {
            e.preventDefault();
            const phoneInput = emergencyForm.querySelector('input[type="tel"]');
            const phone = phoneInput ? phoneInput.value : "+65 8000 0000";
            const phoneDisplay = document.getElementById('emergency-phone-display');
            if (phoneDisplay) phoneDisplay.innerText = phone;
            
            emergencyForm.classList.add('hidden');
            document.getElementById('emergency-success')?.classList.remove('hidden');
        });
    }

    // Navbar scroll effect
    const navbar = document.getElementById('global-navbar');
    if (navbar) {
        window.addEventListener('scroll', () => {
            if (window.scrollY > 20) {
                navbar.classList.add('bg-[#0B1A3D]/90', 'backdrop-blur-md', 'shadow-lg');
                navbar.classList.remove('bg-transparent');
            } else {
                navbar.classList.remove('bg-[#0B1A3D]/90', 'backdrop-blur-md', 'shadow-lg');
                navbar.classList.add('bg-transparent');
            }
        });
    }
});
