// Progressive enhancements for the original portfolio. All primary content stays visible.
const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
const narrowViewport = window.matchMedia('(max-width: 767px)');
const backToTopBtn = document.getElementById('backToTop');
const menu = document.getElementById('mobile-menu');
const menuBtn = document.getElementById('mobile-menu-btn');
menu.inert = true;

function closeMobileMenu(returnFocus = false) {
    const wasOpen = menuBtn.getAttribute('aria-expanded') === 'true';
    menu.classList.remove('mobile-menu-open');
    menu.classList.add('mobile-menu-closed');
    menu.inert = true;
    menuBtn.classList.remove('hamburger-open');
    menuBtn.setAttribute('aria-expanded', 'false');
    if (returnFocus && wasOpen) menuBtn.focus();
}
function toggleMobileMenu() {
    if (menuBtn.getAttribute('aria-expanded') === 'true') return closeMobileMenu();
    menu.classList.remove('mobile-menu-closed');
    menu.classList.add('mobile-menu-open');
    menu.inert = false;
    menuBtn.classList.add('hamburger-open');
    menuBtn.setAttribute('aria-expanded', 'true');
}
document.addEventListener('click', event => {
    if (!menu.contains(event.target) && !menuBtn.contains(event.target)) closeMobileMenu();
});
document.addEventListener('keydown', event => {
    if (event.key === 'Escape') closeMobileMenu(true);
});
window.matchMedia('(min-width: 1100px)').addEventListener('change', () => closeMobileMenu());
menu.addEventListener('focusout', () => {
    requestAnimationFrame(() => {
        if (!menu.contains(document.activeElement) && document.activeElement !== menuBtn) closeMobileMenu();
    });
});
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', () => closeMobileMenu());
});

// Keep the full chronology as the default; filters only narrow the visible roles.
const careerCards = Array.from(document.querySelectorAll('[data-career-focus]'));
const careerFilters = Array.from(document.querySelectorAll('[data-career-filter]'));
const careerFilterStatus = document.getElementById('career-filter-status');
const careerFocusLabels = {all: 'All experience', sales: 'Sales', finance: 'F&I', leadership: 'Leadership'};
let careerFocus = 'all';
function setCareerFocus(focus) {
    if (!Object.hasOwn(careerFocusLabels, focus)) return;
    careerFocus = focus;
    careerCards.forEach(card => {
        card.hidden = focus !== 'all' && !card.dataset.careerFocus.split(' ').includes(focus);
    });
    careerFilters.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.careerFilter === focus)));
    const count = careerCards.filter(card => !card.hidden).length;
    careerFilterStatus.textContent = focus === 'all'
        ? `Showing all ${count} roles · Most recent first`
        : `${count} roles with ${careerFocusLabels[focus]} experience · Most recent first`;
    updateScrollState();
}
careerFilters.forEach(button => {
    button.addEventListener('click', () => setCareerFocus(button.dataset.careerFilter));
});
document.querySelector('.career-browser-tools').hidden = false;

let careerReturnTarget = null;
const switchingDialogs = new WeakSet();
function updateCareerNavigation(dialog) {
    const visibleCards = careerCards.filter(card => !card.hidden);
    const index = visibleCards.findIndex(card => card.getAttribute('aria-controls') === dialog.id);
    dialog.querySelector('.career-dialog-progress').textContent =
        `${careerFocusLabels[careerFocus]} · ${index + 1} of ${visibleCards.length} roles`;
    dialog.querySelectorAll('[data-career-step]').forEach(button => {
        const step = Number(button.dataset.careerStep);
        const nextCard = visibleCards[index + step];
        const direction = step < 0 ? 'Previous' : 'Next';
        button.disabled = !nextCard;
        button.dataset.careerTarget = nextCard?.getAttribute('aria-controls') || '';
        button.setAttribute('aria-label', nextCard
            ? `${direction} role: ${nextCard.querySelector('h3').textContent}`
            : `${direction} role`);
    });
}
function openModal(modalID) {
    const dialog = document.getElementById(modalID);
    if (!(dialog instanceof HTMLDialogElement) || dialog.open) return;
    // Results, strengths, and shared links can point outside the selected focus.
    const card = careerCards.find(item => item.getAttribute('aria-controls') === modalID);
    if (card?.hidden) setCareerFocus('all');
    const previousDialog = document.querySelector('dialog[open]');
    if (previousDialog) {
        switchingDialogs.add(previousDialog);
        if (location.hash === `#career-${previousDialog.id.slice('modal-'.length)}`) {
            history.replaceState(history.state, '', `${location.pathname}${location.search}#career-${modalID.slice('modal-'.length)}`);
        }
        previousDialog.close();
    } else {
        careerReturnTarget = document.activeElement;
    }
    updateCareerNavigation(dialog);
    dialog.querySelector('.role-link-status').textContent = '';
    dialog.showModal();
    dialog.scrollTop = 0;
    dialog.classList.add('active');
    document.body.style.overflow = 'hidden';
    if (previousDialog) dialog.querySelector('.modal-header h3').focus({preventScroll: true});
}
function closeAllModals() {
    document.querySelectorAll('dialog[open]').forEach(dialog => dialog.close());
    document.body.style.overflow = '';
}
document.querySelectorAll('dialog').forEach(dialog => {
    const heading = dialog.querySelector('.modal-header h3');
    heading.tabIndex = -1;
    const navigation = document.createElement('nav');
    navigation.className = 'career-dialog-nav';
    navigation.setAttribute('aria-label', 'Browse career roles');
    navigation.innerHTML = '<p class="career-dialog-progress"></p><div><button type="button" data-career-step="-1"><i class="fas fa-arrow-left" aria-hidden="true"></i> Previous role</button><button type="button" data-career-step="1">Next role <i class="fas fa-arrow-right" aria-hidden="true"></i></button></div>';
    dialog.querySelector('.modal-actions').before(navigation);
    navigation.querySelectorAll('[data-career-step]').forEach(button => {
        button.addEventListener('click', () => {
            if (!button.disabled && button.dataset.careerTarget) openModal(button.dataset.careerTarget);
        });
    });
    dialog.addEventListener('close', () => {
        dialog.classList.remove('active');
        if (switchingDialogs.delete(dialog)) return;
        if (!document.querySelector('dialog[open]')) document.body.style.overflow = '';
        // A direct career link closes back to its timeline card, without adding history.
        const roleAnchor = `#career-${dialog.id.slice('modal-'.length)}`;
        if (window.location.hash === roleAnchor) {
            history.replaceState(history.state, '', `${location.pathname}${location.search}#experience`);
        }
        if (!document.querySelector('dialog[open]') && careerReturnTarget instanceof HTMLElement) {
            const target = careerReturnTarget;
            careerReturnTarget = null;
            if (target.isConnected && !target.closest('[hidden]')) target.focus({preventScroll: true});
        }
    });
    // Only a pointer sequence wholly on the backdrop dismisses the dialog.
    let backdropDown = false;
    const isBackdrop = event => {
        const rect = dialog.getBoundingClientRect();
        return event.target === dialog && (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom);
    };
    dialog.addEventListener('pointerdown', event => { backdropDown = isBackdrop(event); });
    dialog.addEventListener('click', event => {
        if (backdropDown && isBackdrop(event)) dialog.close();
        backdropDown = false;
    });
});

// Role URLs work as ordinary timeline anchors without JavaScript, and open the
// full detail when enhancements are available. Normal button clicks keep the URL.
function syncCareerLink() {
    const role = location.hash.slice('#career-'.length);
    const dialog = location.hash.startsWith('#career-') && document.getElementById(`modal-${role}`);
    if (!(dialog instanceof HTMLDialogElement)) {
        closeAllModals();
        return;
    }
    const trigger = document.getElementById(`career-${role}`);
    if (trigger?.hidden) setCareerFocus('all');
    trigger?.scrollIntoView({block: 'center', behavior: 'instant'});
    trigger?.focus({preventScroll: true});
    openModal(dialog.id);
}
window.addEventListener('hashchange', syncCareerLink);
if (location.hash.startsWith('#career-')) syncCareerLink();

document.querySelectorAll('[data-copy-role]').forEach(button => {
    button.addEventListener('click', async () => {
        const status = button.closest('.modal-actions').querySelector('.role-link-status');
        const url = new URL(location.href);
        url.hash = `career-${button.dataset.copyRole}`;
        status.textContent = '';
        button.disabled = true;
        try {
            await navigator.clipboard.writeText(url.href);
            status.textContent = 'Role link copied.';
        } catch {
            status.textContent = 'Copy is unavailable. Select this address: ';
            const address = document.createElement('span');
            address.className = 'role-link-address';
            address.textContent = url.href;
            status.append(address);
        } finally {
            button.disabled = false;
        }
    });
});

function scrollToTop() {
    window.scrollTo({top: 0, behavior: prefersReducedMotion.matches ? 'instant' : 'smooth'});
    document.querySelector('#navbar a').focus({preventScroll:true});
}
const sectionLinks = Array.from(document.querySelectorAll('.nav-link[href^="#"], .mobile-nav-link[href^="#"], .desktop-navigation > .btn-primary[href^="#"]'));
const linkedSectionIds = new Set(sectionLinks.map(link => link.hash.slice(1)));
const trackedSections = Array.from(document.querySelectorAll('main section[id]')).filter(section => linkedSectionIds.has(section.id));
let scrollFrame = 0;
function updateScrollState() {
    // The fixed home link already serves phones; keep floating UI off their controls.
    const showBackToTop = window.scrollY > 500 && !narrowViewport.matches;
    backToTopBtn.classList.toggle('visible', showBackToTop);
    backToTopBtn.tabIndex = showBackToTop ? 0 : -1;
    backToTopBtn.setAttribute('aria-hidden', String(!showBackToTop));
    let activeSection = '';
    trackedSections.forEach(section => {
        if (section.getBoundingClientRect().top <= 150) activeSection = section.id;
    });
    // The final section may never reach the header in a tall viewport.
    if (window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2) {
        activeSection = trackedSections.at(-1)?.id || activeSection;
    }
    sectionLinks.forEach(link => {
        const active = link.getAttribute('href') === `#${activeSection}`;
        link.classList.toggle('active', active);
        if (active) link.setAttribute('aria-current', 'location');
        else link.removeAttribute('aria-current');
    });
    scrollFrame = 0;
}
window.addEventListener('scroll', () => {
    if (!scrollFrame) scrollFrame = requestAnimationFrame(updateScrollState);
}, {passive:true});
narrowViewport.addEventListener('change', updateScrollState);
updateScrollState();

const heroVisual = document.getElementById('hero-visual');
const heroContainer = document.querySelector('.hero-3d-container');
if (heroVisual && heroContainer) {
    heroVisual.addEventListener('pointermove', event => {
        if (prefersReducedMotion.matches || event.pointerType !== 'mouse') return;
        const rect = heroVisual.getBoundingClientRect();
        const x = (event.clientX - rect.left - rect.width / 2) / rect.width;
        const y = (event.clientY - rect.top - rect.height / 2) / rect.height;
        heroContainer.style.transform = `rotateX(${-y * 5}deg) rotateY(${x * 5}deg)`;
    });
    heroVisual.addEventListener('pointerleave', () => { heroContainer.style.transform = ''; });
    prefersReducedMotion.addEventListener('change', () => { heroContainer.style.transform = ''; });
}

// A deliberate copy action; no messages are sent or contact information collected.
const copyEmailButton = document.getElementById('copy-email');
const copyEmailStatus = document.getElementById('copy-email-status');
if (copyEmailButton && copyEmailStatus) {
    copyEmailButton.addEventListener('click', async () => {
        copyEmailStatus.textContent = '';
        copyEmailButton.disabled = true;
        try {
            await navigator.clipboard.writeText('joegallant@icloud.com');
            copyEmailStatus.textContent = 'Email copied. Ready to paste.';
        } catch {
            copyEmailStatus.textContent = 'Copy is unavailable. Select the email address above to copy it.';
        } finally {
            copyEmailButton.disabled = false;
        }
    });
}
