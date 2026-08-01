/**
 * Pet Health AI — Interactive UI
 */

document.addEventListener('DOMContentLoaded', () => {
    initNavbar();
    initScrollReveal();
    initPredictionForm();
    initProgressBars();
    initCounterAnimation();
    initTryAnother();
});

/* ── Agent loader step animation ── */
const AGENT_STEPS = [
    'SymptomAnalyzer extracting symptoms…',
    'VitalSignsMonitor assessing risk…',
    'MLPredictor running XGBoost model…',
    'TreatmentAdvisor generating plan…',
    'ReportGenerator compiling report…',
];

function animateAgentLoader() {
    const loaderText = document.getElementById('loaderText');
    const dots = document.querySelectorAll('.agent-step-dot');
    if (!loaderText || !dots.length) return;

    let step = 0;
    loaderText.textContent = AGENT_STEPS[0];
    dots[0]?.classList.add('active');

    const interval = setInterval(() => {
        dots[step]?.classList.remove('active');
        step = (step + 1) % AGENT_STEPS.length;
        dots[step]?.classList.add('active');
        loaderText.textContent = AGENT_STEPS[step];
    }, 900);

    return interval;
}

/* ── Try Another Prediction ── */
function initTryAnother() {
    const btn = document.getElementById('tryAnotherBtn');
    const form = document.getElementById('predictionForm');
    const formCard = document.getElementById('predictionFormCard');
    if (!btn || !form) return;

    btn.addEventListener('click', () => {
        form.reset();
        document.getElementById('symptomsInput')?.focus();

        const defaults = {
            age: '5', weight: '25', body_temp: '38.5', heart_rate: '90',
        };
        Object.entries(defaults).forEach(([name, val]) => {
            const field = form.querySelector(`[name="${name}"]`);
            if (field) field.value = val;
        });

        formCard?.scrollIntoView({ behavior: 'smooth', block: 'start' });
        formCard?.classList.add('highlight-form');
        setTimeout(() => formCard?.classList.remove('highlight-form'), 1500);
    });
}

/* ── Sticky navbar scroll effect ── */
function initNavbar() {
    const navbar = document.querySelector('.navbar');
    if (!navbar) return;

    const onScroll = () => {
        navbar.classList.toggle('scrolled', window.scrollY > 50);
    };

    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
}

/* ── Scroll reveal animations ── */
function initScrollReveal() {
    const elements = document.querySelectorAll('.reveal, .reveal-left, .reveal-right');
    if (!elements.length) return;

    const observer = new IntersectionObserver(
        (entries) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('visible');
                    observer.unobserve(entry.target);
                }
            });
        },
        { threshold: 0.12, rootMargin: '0px 0px -40px 0px' }
    );

    elements.forEach((el, i) => {
        el.style.transitionDelay = `${(i % 4) * 0.1}s`;
        observer.observe(el);
    });
}

/* ── Prediction form loader ── */
function initPredictionForm() {
    const form = document.getElementById('predictionForm');
    const loader = document.getElementById('loaderOverlay');
    if (!form || !loader) return;

    form.addEventListener('submit', (e) => {
        const symptoms = form.querySelector('[name="symptoms"]');
        const age = form.querySelector('[name="age"]');
        const weight = form.querySelector('[name="weight"]');
        const bodyTemp = form.querySelector('[name="body_temp"]');
        const heartRate = form.querySelector('[name="heart_rate"]');

        let valid = true;
        [symptoms, age, weight, bodyTemp, heartRate].forEach((field) => {
            if (field && !field.value.trim()) valid = false;
        });

        if (!valid) return;

        if (symptoms.value.trim().length < 10) {
            e.preventDefault();
            showInlineError('Please describe symptoms in more detail (at least 10 characters).');
            return;
        }

        loader.classList.add('active');
        animateAgentLoader();
    });
}

function showInlineError(message) {
    let alert = document.getElementById('inlineAlert');
    if (!alert) {
        alert = document.createElement('div');
        alert.id = 'inlineAlert';
        alert.className = 'alert alert-custom alert-warning mt-3';
        const form = document.getElementById('predictionForm');
        form.parentNode.insertBefore(alert, form);
    }
    alert.innerHTML = `<i class="bi bi-exclamation-triangle-fill"></i> ${message}`;
    alert.scrollIntoView({ behavior: 'smooth', block: 'center' });
}

/* ── Animate progress bars on result ── */
function initProgressBars() {
    const bars = document.querySelectorAll('.progress-bar[data-width]');
    if (!bars.length) return;

    const observer = new IntersectionObserver(
        (entries) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    const bar = entry.target;
                    const width = bar.getAttribute('data-width');
                    setTimeout(() => {
                        bar.style.width = width + '%';
                    }, 200);
                    observer.unobserve(bar);
                }
            });
        },
        { threshold: 0.3 }
    );

    bars.forEach((bar) => {
        bar.style.width = '0%';
        observer.observe(bar);
    });
}

/* ── Hero stat counter animation ── */
function initCounterAnimation() {
    const counters = document.querySelectorAll('[data-count]');
    if (!counters.length) return;

    const animateCounter = (el) => {
        const target = parseFloat(el.getAttribute('data-count'));
        const suffix = el.getAttribute('data-suffix') || '';
        const duration = 1800;
        const start = performance.now();

        const step = (now) => {
            const progress = Math.min((now - start) / duration, 1);
            const eased = 1 - Math.pow(1 - progress, 3);
            const value = target % 1 !== 0
                ? (eased * target).toFixed(1)
                : Math.floor(eased * target);
            el.textContent = value + suffix;
            if (progress < 1) requestAnimationFrame(step);
        };

        requestAnimationFrame(step);
    };

    const observer = new IntersectionObserver(
        (entries) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    animateCounter(entry.target);
                    observer.unobserve(entry.target);
                }
            });
        },
        { threshold: 0.5 }
    );

    counters.forEach((c) => observer.observe(c));
}
