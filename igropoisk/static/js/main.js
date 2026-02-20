// static/js/main.js

// Мобильное меню
document.addEventListener('DOMContentLoaded', function() {
    const mobileMenuBtn = document.querySelector('.mobile-menu-btn');
    const nav = document.querySelector('.nav');
    
    if (mobileMenuBtn && nav) {
        mobileMenuBtn.addEventListener('click', function() {
            nav.classList.toggle('active');
            
            // Изменяем иконку меню
            if (nav.classList.contains('active')) {
                mobileMenuBtn.textContent = '✕';
            } else {
                mobileMenuBtn.textContent = '☰';
            }
        });
        
        // Закрываем меню при клике на ссылку
        nav.querySelectorAll('a').forEach(link => {
            link.addEventListener('click', () => {
                nav.classList.remove('active');
                mobileMenuBtn.textContent = '☰';
            });
        });
        
        // Закрываем меню при клике вне его
        document.addEventListener('click', function(event) {
            if (!nav.contains(event.target) && !mobileMenuBtn.contains(event.target)) {
                nav.classList.remove('active');
                mobileMenuBtn.textContent = '☰';
            }
        });
    }
    
    // Инициализация слайдера
    initSlider();
    
    // Инициализация фильтров
    initFilters();
    
    // Инициализация пагинации
    initPagination();
    
    // Добавляем анимацию появления элементов
    initScrollAnimation();
});

// Слайдер для рекомендуемых игр
function initSlider() {
    const slides = document.querySelectorAll('.featured-slide');
    const dots = document.querySelectorAll('.slider-dot');
    const prevBtn = document.querySelector('.prev');
    const nextBtn = document.querySelector('.next');
    
    if (!slides.length) return;
    
    let currentSlide = 0;
    let slideInterval;
    
    function showSlide(n) {
        // Проверяем границы
        if (n < 0) n = slides.length - 1;
        if (n >= slides.length) n = 0;
        
        // Скрываем все слайды
        slides.forEach(slide => {
            slide.classList.remove('active');
        });
        
        // Обновляем точки
        if (dots.length) {
            dots.forEach(dot => dot.classList.remove('active'));
        }
        
        // Показываем текущий слайд
        slides[n].classList.add('active');
        
        // Активируем точку
        if (dots.length) {
            dots[n].classList.add('active');
        }
        
        currentSlide = n;
    }
    
    function nextSlide() {
        showSlide(currentSlide + 1);
    }
    
    function prevSlide() {
        showSlide(currentSlide - 1);
    }
    
    function startAutoPlay() {
        stopAutoPlay();
        slideInterval = setInterval(nextSlide, 5000);
    }
    
    function stopAutoPlay() {
        if (slideInterval) {
            clearInterval(slideInterval);
        }
    }
    
    // Показываем первый слайд
    showSlide(0);
    startAutoPlay();
    
    // Обработчики событий
    if (nextBtn) {
        nextBtn.addEventListener('click', () => {
            nextSlide();
            stopAutoPlay();
            startAutoPlay();
        });
    }
    
    if (prevBtn) {
        prevBtn.addEventListener('click', () => {
            prevSlide();
            stopAutoPlay();
            startAutoPlay();
        });
    }
    
    // Обработчики для точек
    if (dots.length) {
        dots.forEach((dot, index) => {
            dot.addEventListener('click', () => {
                showSlide(index);
                stopAutoPlay();
                startAutoPlay();
            });
        });
    }
    
    // Останавливаем автопрокрутку при наведении на слайдер
    const slider = document.querySelector('.featured-slider');
    if (slider) {
        slider.addEventListener('mouseenter', stopAutoPlay);
        slider.addEventListener('mouseleave', startAutoPlay);
    }
}

// Фильтрация игр
function initFilters() {
    const filterTabs = document.querySelectorAll('.filter-tab');
    const sortSelect = document.getElementById('sort-by');
    const platformSelect = document.getElementById('platform');
    
    if (filterTabs.length) {
        filterTabs.forEach(tab => {
            tab.addEventListener('click', function() {
                // Убираем активный класс у всех
                filterTabs.forEach(t => t.classList.remove('active'));
                // Добавляем активный класс текущему
                this.classList.add('active');
                
                // Здесь можно добавить логику фильтрации через AJAX
                // или перенаправление с параметрами
                const category = this.textContent.trim().toLowerCase();
                filterGames(category);
            });
        });
    }
    
    if (sortSelect) {
        sortSelect.addEventListener('change', function() {
            filterGames(null, this.value);
        });
    }
    
    if (platformSelect) {
        platformSelect.addEventListener('change', function() {
            filterGames(null, null, this.value);
        });
    }
}

function filterGames(category = null, sort = null, platform = null) {
    // Здесь можно реализовать AJAX запрос для фильтрации
    // или перенаправление на URL с параметрами
    console.log('Filtering:', { category, sort, platform });
    
    // Пример перенаправления:
    // let url = '/games/?';
    // if (category) url += `category=${category}&`;
    // if (sort) url += `sort=${sort}&`;
    // if (platform) url += `platform=${platform}&`;
    // window.location.href = url;
}

// Пагинация
function initPagination() {
    const pageButtons = document.querySelectorAll('.page-btn');
    
    if (pageButtons.length) {
        pageButtons.forEach(btn => {
            btn.addEventListener('click', function() {
                // Убираем активный класс у всех
                pageButtons.forEach(b => b.classList.remove('active'));
                // Добавляем активный класс текущему
                this.classList.add('active');
                
                // Здесь можно добавить загрузку соответствующей страницы
                const page = this.textContent.trim();
                console.log('Loading page:', page);
            });
        });
    }
}

// Анимация появления при скролле
function initScrollAnimation() {
    const animatedElements = document.querySelectorAll('.feature-card, .game-card, .review-card, .article-card');
    
    if (!animatedElements.length) return;
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('fade-in');
                observer.unobserve(entry.target);
            }
        });
    }, {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    });
    
    animatedElements.forEach(element => {
        element.style.opacity = '0';
        observer.observe(element);
    });
}

// Ленивая загрузка изображений
function lazyLoadImages() {
    const images = document.querySelectorAll('img[data-src]');
    
    if (!images.length) return;
    
    const imageObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                img.src = img.dataset.src;
                img.removeAttribute('data-src');
                imageObserver.unobserve(img);
            }
        });
    });
    
    images.forEach(img => imageObserver.observe(img));
}

// Добавление в избранное
function addToFavorites(gameId) {
    // Здесь можно реализовать добавление в избранное через AJAX
    console.log('Adding to favorites:', gameId);
    
    // Пример сохранения в localStorage
    let favorites = JSON.parse(localStorage.getItem('favorites') || '[]');
    
    if (favorites.includes(gameId)) {
        favorites = favorites.filter(id => id !== gameId);
    } else {
        favorites.push(gameId);
    }
    
    localStorage.setItem('favorites', JSON.stringify(favorites));
    
    // Обновляем иконку избранного
    updateFavoriteButton(gameId);
}

function updateFavoriteButton(gameId) {
    const favorites = JSON.parse(localStorage.getItem('favorites') || '[]');
    const favoriteButtons = document.querySelectorAll(`[data-game-id="${gameId}"]`);
    
    favoriteButtons.forEach(btn => {
        if (favorites.includes(gameId)) {
            btn.classList.add('in-favorites');
            btn.innerHTML = '❤️ В избранном';
        } else {
            btn.classList.remove('in-favorites');
            btn.innerHTML = 'Добавить в избранное';
        }
    });
}

// Поиск игр
function searchGames() {
    const searchInput = document.getElementById('search-input');
    const searchResults = document.getElementById('search-results');
    
    if (!searchInput || !searchResults) return;
    
    searchInput.addEventListener('input', debounce(function() {
        const query = this.value.trim();
        
        if (query.length < 3) {
            searchResults.innerHTML = '';
            searchResults.classList.remove('active');
            return;
        }
        
        // Здесь можно сделать AJAX запрос для поиска
        console.log('Searching for:', query);
        
        // Пример заполнения результатов
        searchResults.innerHTML = `
            <div class="search-result-item">
                <a href="/game/cyberpunk-2077/">Cyberpunk 2077</a>
            </div>
            <div class="search-result-item">
                <a href="/game/witcher-3/">The Witcher 3</a>
            </div>
        `;
        searchResults.classList.add('active');
        
    }, 300));
    
    // Закрываем результаты при клике вне
    document.addEventListener('click', (e) => {
        if (!searchInput.contains(e.target) && !searchResults.contains(e.target)) {
            searchResults.classList.remove('active');
        }
    });
}

// Debounce функция для оптимизации
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func.apply(this, args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Инициализация всех функций при загрузке страницы
document.addEventListener('DOMContentLoaded', function() {
    // Обновляем кнопки избранного
    const favoriteButtons = document.querySelectorAll('[data-game-id]');
    favoriteButtons.forEach(btn => {
        const gameId = btn.dataset.gameId;
        updateFavoriteButton(gameId);
        
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            addToFavorites(gameId);
        });
    });
    
    // Инициализируем поиск
    searchGames();
    
    // Ленивая загрузка изображений
    lazyLoadImages();
});

// Обработка ошибок загрузки изображений
document.addEventListener('error', function(e) {
    if (e.target.tagName === 'IMG') {
        e.target.src = '/static/images/placeholder.jpg';
    }
}, true);