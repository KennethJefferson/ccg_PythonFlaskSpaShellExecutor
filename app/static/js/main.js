/**
 * Python Flask SPA - Main JavaScript
 * Handles dynamic status updates and UI interactions
 */

document.addEventListener('DOMContentLoaded', function() {
    // Initialize the application
    init();
});

/**
 * Initialize the application
 */
function init() {
    console.log('Python Flask SPA initialized');
    fetchAppInfo();
    setupEventListeners();
}

/**
 * Fetch application info from the API
 */
async function fetchAppInfo() {
    const appStatus = document.getElementById('app-status');
    const appVersion = document.getElementById('app-version');
    const appFramework = document.getElementById('app-framework');

    try {
        const response = await fetch('/api/info');

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();

        // Update the status panel
        if (appStatus) {
            appStatus.textContent = 'Online';
            appStatus.classList.add('online');
        }

        if (appVersion) {
            appVersion.textContent = data.version || '1.0.0';
        }

        if (appFramework) {
            appFramework.textContent = data.framework || 'Flask';
        }

        console.log('Application info loaded:', data);

    } catch (error) {
        console.error('Error fetching app info:', error);

        if (appStatus) {
            appStatus.textContent = 'Error';
            appStatus.style.color = '#f85149';
        }
    }
}

/**
 * Setup event listeners
 */
function setupEventListeners() {
    // Add click handlers to endpoint links
    const endpoints = document.querySelectorAll('.endpoint code');

    endpoints.forEach(endpoint => {
        endpoint.style.cursor = 'pointer';
        endpoint.title = 'Click to test this endpoint';

        endpoint.addEventListener('click', async function() {
            const path = this.textContent;
            await testEndpoint(path);
        });
    });

    // Add hover effects to feature cards
    const featureCards = document.querySelectorAll('.feature-card');
    featureCards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-4px)';
        });

        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
        });
    });
}

/**
 * Test an API endpoint
 * @param {string} path - The endpoint path to test
 */
async function testEndpoint(path) {
    try {
        const response = await fetch(path);
        const contentType = response.headers.get('content-type');

        if (contentType && contentType.includes('application/json')) {
            const data = await response.json();
            console.log(`Response from ${path}:`, data);
            showNotification(`Endpoint ${path} responded successfully!`, 'success');
        } else {
            console.log(`Response from ${path}: HTML content`);
            showNotification(`Endpoint ${path} returned HTML content`, 'info');
        }

    } catch (error) {
        console.error(`Error testing ${path}:`, error);
        showNotification(`Error testing ${path}: ${error.message}`, 'error');
    }
}

/**
 * Show a notification message
 * @param {string} message - The message to display
 * @param {string} type - The notification type (success, error, info)
 */
function showNotification(message, type = 'info') {
    // Remove any existing notification
    const existing = document.querySelector('.notification');
    if (existing) {
        existing.remove();
    }

    // Create notification element
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.textContent = message;

    // Add styles
    notification.style.cssText = `
        position: fixed;
        bottom: 20px;
        right: 20px;
        padding: 1rem 1.5rem;
        border-radius: 8px;
        font-size: 0.9rem;
        font-weight: 500;
        z-index: 1000;
        animation: slideIn 0.3s ease-out;
        max-width: 400px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
    `;

    // Set colors based on type
    const colors = {
        success: { bg: 'rgba(63, 185, 80, 0.95)', color: '#fff' },
        error: { bg: 'rgba(248, 81, 73, 0.95)', color: '#fff' },
        info: { bg: 'rgba(88, 166, 255, 0.95)', color: '#fff' }
    };

    const colorConfig = colors[type] || colors.info;
    notification.style.background = colorConfig.bg;
    notification.style.color = colorConfig.color;

    // Add to document
    document.body.appendChild(notification);

    // Auto remove after 3 seconds
    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease-in forwards';
        setTimeout(() => notification.remove(), 300);
    }, 3000);
}

/**
 * Periodically check the health endpoint
 */
function startHealthCheck() {
    setInterval(async () => {
        try {
            const response = await fetch('/health');
            const data = await response.json();

            if (data.status === 'ok') {
                console.log('Health check passed');
            }
        } catch (error) {
            console.error('Health check failed:', error);
        }
    }, 30000); // Check every 30 seconds
}

// Add CSS animation for notifications
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }

    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

// Start health checks
startHealthCheck();
