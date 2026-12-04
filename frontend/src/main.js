import './styles/dashboard.css';

import { API } from './services/api.js';

import { renderDashboard } from './components/dashboard.js';

import { renderInventory } from './components/inventory.js';

import { renderAlerts } from './components/alerts.js';

import { NetworkTopology } from './components/topology.js';

import { connectWebSocket } from './services/websocket.js';

document.querySelector('#app').innerHTML = renderDashboard();

document.title = 'NETSIGHT | Network Intelligence';

let topology;

try {
    topology = new NetworkTopology(
        document.querySelector('#network-canvas')
    );
} catch (error) {
    console.error(error);

    document.querySelector('#network-canvas').textContent =
        'WebGL visualization is unavailable on this device.';
}

const operationStatus =
    document.querySelector('#operation-status');

const systemStatus =
    document.querySelector('#system-status');

let busy = false;


async function refreshDashboard() {

    const [health, devices, summary, events] =
        await Promise.all([
            API.getHealth(),
            API.getDevices(),
            API.getSecuritySummary(),
            API.getSecurityEvents()
        ]);

    systemStatus.textContent =
        health.status === 'healthy'
            ? '● System Online'
            : '● System Unavailable';

    systemStatus.style.color = '#4ade80';

    document.querySelector('#total-devices').textContent =
        summary.total_devices;

    document.querySelector('#online-devices').textContent =
        devices.filter(device => device.status === 'online').length;

    document.querySelector('#average-risk').textContent =
        summary.average_risk;

    document.querySelector('#total-alerts').textContent =
        events.length;

    renderInventory(devices);
    renderAlerts(events);
    topology?.update(devices);
}


async function runOperation(operation, message) {

    if (busy) return;

    busy = true;

    const buttons = document.querySelectorAll('.controls button');

    buttons.forEach(button => button.disabled = true);

    operationStatus.textContent = message;

    try {

        await operation();
        await refreshDashboard();

        operationStatus.textContent =
            'Operation completed successfully.';

    } catch (error) {

        console.error(error);

        operationStatus.textContent = error.message;

    } finally {

        busy = false;

        buttons.forEach(button => button.disabled = false);
    }
}


document.querySelector('#scan-btn').addEventListener(
    'click',
    () => runOperation(async () => {

        const network =
            document.querySelector('#network-input').value.trim();

        await API.scanNetwork(network);
        await API.assessNetwork();

    }, 'Discovering authorized network devices...')
);


document.querySelector('#assess-btn').addEventListener(
    'click',
    () => runOperation(
        () => API.assessNetwork(),
        'Assessing network risk...'
    )
);


document.querySelector('#refresh-btn').addEventListener(
    'click',
    () => runOperation(
        async () => {},
        'Refreshing dashboard...'
    )
);


refreshDashboard().catch(error => {

    console.error(error);

    systemStatus.textContent = '● Connection Failed';
    systemStatus.style.color = '#f87171';

    operationStatus.textContent =
        'Unable to connect to FastAPI backend.';
});

const disconnectWebSocket = connectWebSocket(
    async data => {

        if (busy) return;

        try {

            await refreshDashboard();

            operationStatus.textContent =
                `Live update: ${data.devices_found} devices detected`;

        } catch (error) {

            console.error(
                'Live dashboard update failed', error
            );

        }
    }
);

window.addEventListener(
    'beforeunload',
    disconnectWebSocket
);