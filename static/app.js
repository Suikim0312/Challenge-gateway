const API_URL = '/api/v1';
let token = localStorage.getItem('token');
let user = null;
let favorites = [];

const navLinks = document.getElementById('navLinks');
const appContainer = document.getElementById('app-container');

async function init() {
    if (token) {
        await fetchUser();
        if (user) {
            await fetchFavorites();
        }
    }
    renderNav();
    window.navigate(window.renderHome);
}

// ---- NAVIGATION & TRANSITION ----
window.navigate = async function(pageFn, ...args) {
    appContainer.style.opacity = '0';
    appContainer.style.transform = 'translateY(10px)';
    
    // Wait for CSS transition to finish fading out
    setTimeout(async () => {
        await pageFn(...args);
        
        // Let the DOM update before fading in
        requestAnimationFrame(() => {
            appContainer.style.opacity = '1';
            appContainer.style.transform = 'translateY(0)';
        });
    }, 250);
}

async function apiCall(endpoint, method = 'GET', body = null) {
    const headers = {};
    if (token) headers['Authorization'] = `Bearer ${token}`;
    let options = { method, headers };
    if (body) {
        if (body instanceof URLSearchParams) {
            headers['Content-Type'] = 'application/x-www-form-urlencoded';
            options.body = body;
        } else {
            headers['Content-Type'] = 'application/json';
            options.body = JSON.stringify(body);
        }
    }
    const res = await fetch(`${API_URL}${endpoint}`, options);
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || 'Қате пайда болды');
    return data;
}

async function fetchUser() {
    try {
        user = await apiCall('/auth/me');
    } catch (e) {
        window.logout(false);
    }
}

async function fetchFavorites() {
    if (!user) return;
    try {
        favorites = await apiCall('/favorites/');
    } catch (e) { console.error(e); }
}

function renderNav() {
    if (user) {
        navLinks.innerHTML = `
            <a onclick="window.navigate(window.renderHome)" style="cursor:pointer;">Іздеу</a>
            <a onclick="window.navigate(window.renderFavorites)" style="cursor:pointer;">Таңдаулылар</a>
            <a onclick="window.navigate(window.renderProfile)" style="cursor:pointer;">Профиль</a>
            ${user.role === 'admin' ? '<a onclick="window.navigate(window.renderAdmin)" style="cursor:pointer; color: #10b981;">Админ-панель</a>' : ''}
            <a onclick="window.logout()" style="cursor:pointer; color: #ec4899;">Шығу</a>
        `;
    } else {
        navLinks.innerHTML = `
            <a onclick="window.navigate(window.renderHome)" style="cursor:pointer;">Іздеу</a>
            <a onclick="window.navigate(window.renderRegister)" style="cursor:pointer;">Тіркелу</a>
            <a onclick="window.navigate(window.renderLogin)" style="cursor:pointer; color: #6366f1;">Кіру</a>
        `;
    }
}

// ---- PAGES ----

window.renderAdmin = function() {
    if (!user || user.role !== 'admin') return window.navigate(window.renderHome);
    
    appContainer.innerHTML = `
        <div class="hero" style="padding-bottom: 2rem;">
            <h1 style="color: #10b981;">Админ-панель</h1>
            <p>Жаңа сайыстарды қосу (Добавление новых соревнований)</p>
        </div>
        <div class="glass-card" style="max-width: 600px; margin: 0 auto;">
            <form onsubmit="window.createCompetition(event)">
                <input type="text" id="compTitle" placeholder="Атауы (Название)" required>
                <input type="text" id="compSlug" placeholder="Сілтеме (Slug: e.g. hack-2026)" required>
                <textarea id="compDesc" placeholder="Толық сипаттамасы (Описание)" rows="3" required style="width:100%; padding:0.8rem; margin-bottom:1rem; border-radius:8px; border:1px solid rgba(255,255,255,0.2); background:rgba(255,255,255,0.1); color:#fff;"></textarea>
                <input type="text" id="compCountry" placeholder="Ел (Страна)" required>
                <div style="display: flex; gap: 1rem; margin-bottom: 1rem;">
                    <select id="compFormat" style="flex: 1; padding: 0.8rem; border-radius: 8px; border: 1px solid rgba(255,255,255,0.2); background: rgba(0,0,0,0.5); color: #fff;">
                        <option value="online">Online</option>
                        <option value="offline">Offline</option>
                        <option value="hybrid">Hybrid</option>
                    </select>
                    <select id="compDiff" style="flex: 1; padding: 0.8rem; border-radius: 8px; border: 1px solid rgba(255,255,255,0.2); background: rgba(0,0,0,0.5); color: #fff;">
                        <option value="Бастаушы">Бастаушы</option>
                        <option value="Орташа">Орташа</option>
                        <option value="Қиын">Қиын</option>
                    </select>
                </div>
                <button type="submit" class="btn primary-btn" style="width:100%; background: #10b981; border-color: #10b981;">Жариялау (Опубликовать)</button>
            </form>
        </div>
    `;
}

window.createCompetition = async function(e) {
    e.preventDefault();
    const btn = e.target.querySelector('button');
    btn.disabled = true;
    btn.innerText = 'Жүктелуде...';
    
    try {
        const body = {
            title: document.getElementById('compTitle').value,
            slug: document.getElementById('compSlug').value,
            description: document.getElementById('compDesc').value,
            short_description: document.getElementById('compDesc').value.substring(0, 50) + '...',
            format: document.getElementById('compFormat').value,
            difficulty_level: document.getElementById('compDiff').value,
            country: document.getElementById('compCountry').value,
            status: "published"
        };
        
        await apiCall('/competitions/', 'POST', body);
        alert("Сәтті қосылды! (Успешно добавлено!)");
        window.navigate(window.renderHome);
    } catch (err) {
        alert(err.message);
        btn.disabled = false;
        btn.innerText = 'Жариялау (Опубликовать)';
    }
}

window.renderHome = async function(searchQuery = '') {
    appContainer.innerHTML = `
        <div class="hero">
            <h1>Келесі үлкен сайысыңызды табыңыз</h1>
            <p>Бүкіл әлем бойынша хакатондар, олимпиадалар және технологиялық жарыстарды табыңыз.</p>
        </div>
        <div class="search-bar">
            <input type="text" id="searchInput" placeholder="Сайыстарды іздеу..." value="${searchQuery}" onkeyup="if(event.key === 'Enter') window.handleSearch()">
            <button class="btn primary-btn" onclick="window.handleSearch()">Іздеу</button>
        </div>
        <div id="compsLoading" style="text-align:center; margin-top:2rem;">Сайыстар жүктелуде...</div>
        <div id="compsGrid" class="competition-grid"></div>
    `;

    try {
        const comps = await apiCall(`/competitions/?limit=50&search=${encodeURIComponent(searchQuery)}`);
        document.getElementById('compsLoading').classList.add('hidden');
        renderCompGrid(comps, document.getElementById('compsGrid'));
    } catch (e) {
        document.getElementById('compsLoading').innerText = 'Сайыстарды жүктеу мүмкін болмады.';
        console.error(e);
    }
}

window.handleSearch = function() {
    const q = document.getElementById('searchInput').value;
    window.navigate(window.renderHome, q);
}

window.renderFavorites = async function() {
    if (!user) return window.renderLogin('Таңдаулыларыңызды көру үшін жүйеге кіріңіз.');
    
    appContainer.innerHTML = `
        <div class="hero" style="padding-bottom: 2rem;">
            <h1>Менің сақталған сайыстарым</h1>
            <p>Барлық сақталған іс-шараларды осы жерден таба аласыз.</p>
        </div>
        <div id="compsGrid" class="competition-grid"></div>
    `;
    await fetchFavorites();
    renderCompGrid(favorites, document.getElementById('compsGrid'));
}

window.renderProfile = function() {
    if (!user) return window.renderLogin('Профиліңізді көру үшін жүйеге кіріңіз.');
    appContainer.innerHTML = `
        <div class="hero" style="padding-bottom: 2rem;">
            <h1>Менің профилім</h1>
        </div>
        <div class="glass-card" style="max-width: 600px; margin: 0 auto; text-align: center;">
            <div style="font-size: 4rem; margin-bottom: 1rem;">👤</div>
            <h2>${user.username}</h2>
            <p style="margin-top: 1rem; color: #fff;">Электрондық пошта: ${user.email}</p>
            <p style="margin-top: 0.5rem; color: var(--primary);">Рөлі: ${user.role.toUpperCase()}</p>
            <div style="margin-top: 2rem;">
                <p>Сақталған сайыстар: <b style="color: var(--accent);">${favorites.length}</b></p>
            </div>
            <button class="btn outline-btn" style="margin-top: 2rem; color: #ec4899; border-color: #ec4899;" onclick="window.logout()">Шығу</button>
        </div>
    `;
}

window.renderLogin = function(message = '') {
    appContainer.innerHTML = `
        <div class="hero" style="padding-bottom: 2rem;">
            <h1>Қайта оралуыңызбен</h1>
            ${message ? `<p style="color: #ec4899; font-weight: bold;">${message}</p>` : `<p>Сүйікті хакатондарыңызды сақтау үшін жүйеге кіріңіз.</p>`}
        </div>
        <div class="glass-card" style="max-width: 400px; margin: 0 auto;">
            <form id="authForm" onsubmit="window.handleAuth(event, 'login')">
                <input type="text" id="authUsername" placeholder="Пайдаланушы аты" required>
                <input type="password" id="authPassword" placeholder="Құпия сөз" required>
                <button type="submit" class="btn primary-btn" style="width:100%; margin-top:1rem;">Кіру</button>
                <p class="toggle-auth" style="margin-top: 1.5rem; text-align: center; font-size: 0.9rem;">
                    Аккаунтыңыз жоқ па? <span onclick="window.navigate(window.renderRegister)" style="color: var(--primary); cursor: pointer; font-weight: 600;">Осында тіркеліңіз</span>
                </p>
            </form>
            <div id="authError" class="error-text hidden" style="color: var(--accent); margin-top: 1rem; text-align: center;"></div>
        </div>
    `;
}

window.renderRegister = function(message = '') {
    appContainer.innerHTML = `
        <div class="hero" style="padding-bottom: 2rem;">
            <h1>Аккаунт жасау</h1>
            ${message ? `<p style="color: #ec4899; font-weight: bold;">${message}</p>` : `<p>Бүгін Challenge Gateway-ге қосылыңыз.</p>`}
        </div>
        <div class="glass-card" style="max-width: 400px; margin: 0 auto;">
            <form id="authForm" onsubmit="window.handleAuth(event, 'register')">
                <input type="email" id="authEmail" placeholder="Электрондық пошта" required>
                <input type="text" id="authUsername" placeholder="Пайдаланушы аты" required>
                <input type="password" id="authPassword" placeholder="Құпия сөз" required>
                <button type="submit" class="btn primary-btn" style="width:100%; margin-top:1rem;">Тіркелу</button>
                <p class="toggle-auth" style="margin-top: 1.5rem; text-align: center; font-size: 0.9rem;">
                    Аккаунтыңыз бар ма? <span onclick="window.navigate(window.renderLogin)" style="color: var(--primary); cursor: pointer; font-weight: 600;">Осында кіріңіз</span>
                </p>
            </form>
            <div id="authError" class="error-text hidden" style="color: var(--accent); margin-top: 1rem; text-align: center;"></div>
        </div>
    `;
}

// ---- ACTIONS ----

window.handleAuth = async function(e, mode) {
    e.preventDefault();
    const username = document.getElementById('authUsername').value;
    const password = document.getElementById('authPassword').value;
    const errorEl = document.getElementById('authError');
    const btn = e.target.querySelector('button');

    try {
        btn.disabled = true;
        btn.innerText = 'Жүктелуде...';

        if (mode === 'login') {
            const params = new URLSearchParams();
            params.append('username', username);
            params.append('password', password);
            const res = await apiCall('/auth/login', 'POST', params);
            token = res.access_token;
        } else {
            const email = document.getElementById('authEmail').value;
            await apiCall('/auth/register', 'POST', { email, username, password });
            const params = new URLSearchParams();
            params.append('username', username);
            params.append('password', password);
            const res = await apiCall('/auth/login', 'POST', params);
            token = res.access_token;
        }
        
        localStorage.setItem('token', token);
        await fetchUser();
        await fetchFavorites();
        
        renderNav();
        window.navigate(window.renderHome);
    } catch (err) {
        errorEl.innerText = err.message || "Аутентификация сәтсіз аяқталды";
        errorEl.classList.remove('hidden');
        btn.disabled = false;
        btn.innerText = mode === 'login' ? 'Кіру' : 'Тіркелу';
    }
}

window.toggleFav = async function(id) {
    if (!user) {
        window.navigate(window.renderRegister, 'Сайыстарды таңдаулыларға сақтау үшін сіз тіркелуіңіз немесе жүйеге кіруіңіз керек!');
        return;
    }
    const isFav = favorites.find(f => f.id === id);
    try {
        if (isFav) {
            await apiCall(`/favorites/${id}`, 'DELETE');
        } else {
            await apiCall(`/favorites/${id}`, 'POST');
        }
        await fetchFavorites();
        
        const h1Text = appContainer.querySelector('h1') ? appContainer.querySelector('h1').innerText : '';
        if (h1Text.includes('сақталған сайыстарым')) {
            window.renderFavorites(); // Update list silently
        } else if (h1Text.includes('профилім')) {
            window.renderProfile(); // Update profile counts
        } else {
            // Update button UI directly without full page reload for better UX
            const cards = document.querySelectorAll('.comp-card');
            cards.forEach(card => {
                if (card.innerHTML.includes(id)) {
                    const btn = card.querySelector('.icon-btn');
                    const textBtn = card.querySelector('.outline-btn');
                    const nowFav = favorites.find(f => f.id === id);
                    if (nowFav) {
                        btn.classList.add('fav-active');
                        btn.innerText = '♥';
                        if(textBtn) textBtn.innerText = 'Сақталды';
                    } else {
                        btn.classList.remove('fav-active');
                        btn.innerText = '♡';
                        if(textBtn) textBtn.innerText = 'Сақтау';
                    }
                }
            });
        }
    } catch(e) { 
        alert(e.message); 
    }
}

window.logout = function(reRender = true) {
    localStorage.removeItem('token');
    token = null; user = null; favorites = [];
    if (reRender) {
        renderNav(); 
        window.navigate(window.renderHome);
    }
}

// Helpers
function renderCompGrid(comps, container) {
    container.innerHTML = '';
    if (comps.length === 0) {
        container.innerHTML = '<p style="text-align:center; grid-column: 1/-1;">Сайыстар табылмады.</p>';
        return;
    }

    const favIds = favorites.map(f => f.id);

    comps.forEach(comp => {
        const isFav = favIds.includes(comp.id);
        const card = document.createElement('div');
        card.className = 'glass-card comp-card';
        card.innerHTML = `
            <div>
                <div style="display: flex; justify-content: space-between; align-items: flex-start;">
                    <div class="tags">
                        <span class="tag">${comp.format.toUpperCase()}</span>
                        <span class="tag" style="background: rgba(236, 72, 153, 0.2); color: #fbcfe8;">${comp.difficulty_level}</span>
                    </div>
                    <button class="icon-btn ${isFav ? 'fav-active' : ''}" onclick="window.toggleFav('${comp.id}')">
                        ${isFav ? '♥' : '♡'}
                    </button>
                </div>
                <h3 style="margin-top: 1rem;">${comp.title}</h3>
                <p style="margin-bottom: 0.5rem; color: #fff; font-size: 0.9rem;">📍 ${comp.city ? comp.city + ', ' : ''}${comp.country || 'Онлайн'}</p>
                <p>${comp.short_description || comp.description.substring(0, 100) + '...'}</p>
            </div>
            <div style="margin-top: 1.5rem; display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <p style="font-size: 0.8rem; color: var(--text-muted);">Мерзімі: <span style="color:var(--text-main);">${comp.registration_deadline ? new Date(comp.registration_deadline).toLocaleDateString() : 'Белгісіз'}</span></p>
                    <p style="font-size: 0.8rem; color: var(--text-muted);">Жүлде: <span style="color:#10b981; font-weight: bold;">${comp.prize_info || '-'}</span></p>
                </div>
                <button class="btn outline-btn" style="padding: 0.4rem 1rem; font-size: 0.8rem;" onclick="window.toggleFav('${comp.id}')">
                    ${isFav ? 'Сақталды' : 'Сақтау'}
                </button>
            </div>
        `;
        container.appendChild(card);
    });
}

// Start
init();
