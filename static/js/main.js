(function () {
    'use strict';

    const loader = document.getElementById('page-loader');

    function showLoader() {
        if (loader) {
            loader.classList.add('show');
            loader.style.display = 'flex';
        }
    }

    function hideLoader() {
        if (loader) {
            loader.classList.remove('show');
            loader.style.display = 'none';
        }
    }

    function handlePageError(message) {
        hideLoader();
        console.error('Page error:', message);
        const container = document.querySelector('main .container') || document.querySelector('main');
        if (container && !document.querySelector('.alert-danger')) {
            const alert = document.createElement('div');
            alert.className = 'alert alert-danger alert-dismissible fade show rounded-4 shadow-sm mx-3 mt-3';
            alert.innerHTML = '<i class="bi bi-exclamation-triangle-fill me-2"></i>' +
                (message || 'Something went wrong. Please try again.') +
                '<button type="button" class="btn-close" data-bs-dismiss="alert"></button>';
            container.prepend(alert);
        }
    }

    window.addEventListener('error', function (e) {
        const msg = e.message || 'Unknown error';
        if (msg.includes('__chromium_devtools_metrics_reporter')) return;
        if (msg.includes('ResizeObserver')) return;
        handlePageError(msg);
        return false;
    });

    window.addEventListener('unhandledrejection', function (e) {
        handlePageError(e.reason ? e.reason.message || String(e.reason) : 'Promise rejected');
    });

    document.addEventListener('DOMContentLoaded', function () {
        try {
            if (typeof bootstrap === 'undefined') {
                console.warn('Bootstrap not loaded, some features may not work');
            } else {
                document.querySelectorAll('[data-bs-toggle="tooltip"]').forEach(function (el) {
                    try { new bootstrap.Tooltip(el); } catch (e) { /* skip */ }
                });

                document.querySelectorAll('.toast').forEach(function (t) {
                    try { new bootstrap.Toast(t).show(); } catch (e) { /* skip */ }
                });
            }
        } catch (e) {
            console.warn('Bootstrap init error:', e);
        }

        try {
            const progressBars = document.querySelectorAll('.progress-bar');
            if (progressBars.length && 'IntersectionObserver' in window) {
                var observer = new IntersectionObserver(function (entries) {
                    entries.forEach(function (entry) {
                        if (entry.isIntersecting) {
                            var bar = entry.target;
                            var width = bar.style.width;
                            bar.style.width = '0%';
                            setTimeout(function () { bar.style.width = width; }, 100);
                            observer.unobserve(bar);
                        }
                    });
                }, { threshold: 0.1 });

                progressBars.forEach(function (bar) { observer.observe(bar); });
            }
        } catch (e) {
            console.warn('Progress bar animation error:', e);
        }

        try {
            var alerts = document.querySelectorAll('.alert-dismissible');
            alerts.forEach(function (alert) {
                setTimeout(function () {
                    try {
                        var bsAlert = new bootstrap.Alert(alert);
                        bsAlert.close();
                    } catch (e) { /* already closed */ }
                }, 6000);
            });
        } catch (e) { /* skip */ }
    });

    document.addEventListener('visibilitychange', function () {
        if (document.visibilityState === 'visible') {
            hideLoader();
        }
    });

    window.addEventListener('load', function () {
        hideLoader();
    });

    setTimeout(function () {
        hideLoader();
    }, 5000);

    var links = document.querySelectorAll('a:not([target="_blank"]):not([href^="#"]):not([href^="javascript"]):not([download])');
    links.forEach(function (link) {
        link.addEventListener('click', function (e) {
            var href = link.getAttribute('href');
            if (href && !href.startsWith('#') && !href.startsWith('javascript:') && !e.ctrlKey && !e.metaKey) {
                showLoader();
            }
        });
    });

})();
