const API_BASE = '/api/v1';

async function request(endpoint, options = {}) {

    const response = await fetch(
        `${API_BASE}${endpoint}`,
        {
            ...options,
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            }
        }
    );

    if (!response.ok) {
        throw new Error(
            `API request failed: ${response.status}`
        );
    }

    return response.json();
}

export const API = {

    getHealth() {
        return request('/health');
    },

    getDevices() {
        return request('/devices?limit=500');
    },

    getDevice(id) {
        return request(`/devices/${id}`);
    },

    getSecuritySummary() {
        return request('/security/summary');
    },

    getSecurityEvents() {
        return request('/security/events');
    },

    scanNetwork(network) {
        return request('/discovery/scan', {
            method: 'POST',
            body: JSON.stringify({ network })
        });
    },

    assessNetwork() {
        return request('/security/assess', {
            method: 'POST'
        });
    }

};