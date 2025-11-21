// ================================
// AI Agent Era Website JavaScript
// ================================

document.addEventListener('DOMContentLoaded', function() {

    // ================================
    // Theme Toggle (Dark/Light Mode)
    // ================================
    const themeToggle = document.getElementById('theme-toggle');
    const htmlElement = document.documentElement;

    // Check for saved theme preference or default to light mode
    const currentTheme = localStorage.getItem('theme') || 'light';
    htmlElement.setAttribute('data-theme', currentTheme);

    themeToggle.addEventListener('click', function() {
        const theme = htmlElement.getAttribute('data-theme');
        const newTheme = theme === 'light' ? 'dark' : 'light';

        htmlElement.setAttribute('data-theme', newTheme);
        localStorage.setItem('theme', newTheme);

        // Add animation effect
        themeToggle.style.transform = 'rotate(360deg)';
        setTimeout(() => {
            themeToggle.style.transform = 'rotate(0deg)';
        }, 300);
    });

    // ================================
    // Reading Progress Bar
    // ================================
    const progressBar = document.querySelector('.reading-progress');

    window.addEventListener('scroll', function() {
        const windowHeight = window.innerHeight;
        const documentHeight = document.documentElement.scrollHeight - windowHeight;
        const scrolled = window.scrollY;
        const progress = (scrolled / documentHeight) * 100;

        progressBar.style.width = progress + '%';
    });

    // ================================
    // Smooth Scroll for Navigation Links
    // ================================
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));

            if (target) {
                const navHeight = document.querySelector('.nav-container').offsetHeight;
                const targetPosition = target.offsetTop - navHeight - 20;

                window.scrollTo({
                    top: targetPosition,
                    behavior: 'smooth'
                });
            }
        });
    });

    // ================================
    // Intersection Observer for Fade-in Animations
    // ================================
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, observerOptions);

    // Observe all content sections
    document.querySelectorAll('.content, .insight-box, .data-comparison, .expert-quote').forEach(el => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(20px)';
        el.style.transition = 'opacity 0.6s ease-out, transform 0.6s ease-out';
        observer.observe(el);
    });

    // ================================
    // Sticky Navigation
    // ================================
    const nav = document.querySelector('.nav-container');
    let lastScrollTop = 0;

    window.addEventListener('scroll', function() {
        const scrollTop = window.scrollY || document.documentElement.scrollTop;

        if (scrollTop > 100) {
            nav.style.boxShadow = '0 2px 10px rgba(0,0,0,0.1)';
        } else {
            nav.style.boxShadow = 'none';
        }

        lastScrollTop = scrollTop;
    });

    // ================================
    // Add hover effects to cards
    // ================================
    const cards = document.querySelectorAll('.adoption-card, .company-card, .source-card, .challenge-card');

    cards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-4px)';
        });

        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
        });
    });

    // ================================
    // External Links - Open in New Tab
    // ================================
    document.querySelectorAll('a[href^="http"]').forEach(link => {
        if (!link.href.includes(window.location.hostname)) {
            link.setAttribute('target', '_blank');
            link.setAttribute('rel', 'noopener noreferrer');
        }
    });

    // ================================
    // Print Function
    // ================================
    window.printPage = function() {
        window.print();
    };

    // ================================
    // Copy Link to Clipboard (for sections)
    // ================================
    document.querySelectorAll('.section-header').forEach(header => {
        header.style.cursor = 'pointer';
        header.setAttribute('title', 'Click to copy link to this section');

        header.addEventListener('click', function() {
            const section = this.closest('.section');
            const sectionId = section.getAttribute('id');

            if (sectionId) {
                const url = window.location.origin + window.location.pathname + '#' + sectionId;
                navigator.clipboard.writeText(url).then(() => {
                    // Show feedback
                    const originalTitle = header.getAttribute('title');
                    header.setAttribute('title', 'Link copied!');
                    setTimeout(() => {
                        header.setAttribute('title', originalTitle);
                    }, 2000);
                });
            }
        });
    });

    // ================================
    // Stats Animation (Count-up effect)
    // ================================
    function animateValue(element, start, end, duration) {
        let startTimestamp = null;
        const step = (timestamp) => {
            if (!startTimestamp) startTimestamp = timestamp;
            const progress = Math.min((timestamp - startTimestamp) / duration, 1);

            const currentValue = Math.floor(progress * (end - start) + start);

            // Format number with commas
            element.textContent = currentValue.toLocaleString();

            if (progress < 1) {
                window.requestAnimationFrame(step);
            } else {
                element.textContent = end.toLocaleString();
            }
        };
        window.requestAnimationFrame(step);
    }

    // Observe stat numbers for animation
    const statObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting && !entry.target.classList.contains('animated')) {
                const text = entry.target.textContent;
                const match = text.match(/\d+/);

                if (match) {
                    const value = parseInt(match[0]);
                    if (value > 100) {
                        entry.target.classList.add('animated');
                        animateValue(entry.target, 0, value, 1500);
                    }
                }
            }
        });
    }, { threshold: 0.5 });

    document.querySelectorAll('.stat-number, .insight-stat, .adoption-stat').forEach(stat => {
        statObserver.observe(stat);
    });

    // ================================
    // Enhanced Scroll Effects
    // ================================
    let ticking = false;

    function updateScrollEffects() {
        const scrolled = window.scrollY;

        // Parallax effect for hero section
        const hero = document.querySelector('.hero');
        if (hero && scrolled < window.innerHeight) {
            hero.style.transform = `translateY(${scrolled * 0.5}px)`;
            hero.style.opacity = 1 - (scrolled / window.innerHeight);
        }

        ticking = false;
    }

    window.addEventListener('scroll', function() {
        if (!ticking) {
            window.requestAnimationFrame(updateScrollEffects);
            ticking = true;
        }
    });

    // ================================
    // Mobile Menu Toggle (if needed)
    // ================================
    const navToggle = document.createElement('button');
    navToggle.classList.add('nav-toggle');
    navToggle.innerHTML = '☰';
    navToggle.style.display = 'none';

    if (window.innerWidth <= 768) {
        const navContent = document.querySelector('.nav-content');
        navContent.insertBefore(navToggle, navContent.firstChild);
        navToggle.style.display = 'block';

        navToggle.addEventListener('click', function() {
            const navMenu = document.querySelector('.nav-menu');
            navMenu.classList.toggle('active');
        });
    }

    // ================================
    // Enhanced Quote Styling
    // ================================
    document.querySelectorAll('.expert-quote').forEach(quote => {
        quote.addEventListener('mouseenter', function() {
            this.style.borderLeftWidth = '6px';
        });

        quote.addEventListener('mouseleave', function() {
            this.style.borderLeftWidth = '4px';
        });
    });

    // ================================
    // Lazy Loading for Performance
    // ================================
    if ('IntersectionObserver' in window) {
        const imageObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const img = entry.target;
                    img.src = img.dataset.src;
                    img.classList.remove('lazy');
                    imageObserver.unobserve(img);
                }
            });
        });

        document.querySelectorAll('img.lazy').forEach(img => {
            imageObserver.observe(img);
        });
    }

    // ================================
    // Reading Time Estimator
    // ================================
    function calculateReadingTime() {
        const text = document.querySelector('main').textContent;
        const words = text.trim().split(/\s+/).length;
        const wordsPerMinute = 200;
        const minutes = Math.ceil(words / wordsPerMinute);
        return minutes;
    }

    // Update reading time in hero if element exists
    const readingTime = calculateReadingTime();
    document.querySelectorAll('.meta-item').forEach(item => {
        if (item.textContent.includes('min read')) {
            item.textContent = `${readingTime} min read`;
        }
    });

    // ================================
    // Add Tooltips for Technical Terms
    // ================================
    const technicalTerms = {
        'AGI': 'Artificial General Intelligence - AI that can understand, learn, and apply knowledge across a wide range of tasks at human level',
        'LLM': 'Large Language Model - AI models trained on vast amounts of text data',
        'RAG': 'Retrieval-Augmented Generation - Technique to enhance AI responses with relevant information',
        'RLHF': 'Reinforcement Learning from Human Feedback - Training method to align AI with human preferences',
        'TAM': 'Total Addressable Market - The total revenue opportunity available',
        'ARR': 'Annual Recurring Revenue - Yearly subscription revenue'
    };

    Object.keys(technicalTerms).forEach(term => {
        const regex = new RegExp(`\\b${term}\\b`, 'g');
        document.querySelectorAll('p, li').forEach(element => {
            if (element.textContent.match(regex) && !element.querySelector('.tooltip')) {
                element.innerHTML = element.innerHTML.replace(
                    regex,
                    `<span class="tooltip" title="${technicalTerms[term]}">${term}</span>`
                );
            }
        });
    });

    // ================================
    // Performance Monitoring
    // ================================
    window.addEventListener('load', function() {
        // Log performance metrics (optional - for debugging)
        if (window.performance) {
            const perfData = window.performance.timing;
            const pageLoadTime = perfData.loadEventEnd - perfData.navigationStart;
            console.log(`Page load time: ${pageLoadTime}ms`);
        }
    });

    // ================================
    // Initialize
    // ================================
    console.log('AI Agent Era website initialized');
    console.log(`Reading time: ${readingTime} minutes`);
});

// ================================
// Service Worker Registration (Optional - for offline support)
// ================================
if ('serviceWorker' in navigator) {
    window.addEventListener('load', function() {
        // Uncomment to enable service worker
        // navigator.serviceWorker.register('/sw.js').then(function(registration) {
        //     console.log('ServiceWorker registration successful');
        // }, function(err) {
        //     console.log('ServiceWorker registration failed: ', err);
        // });
    });
}
