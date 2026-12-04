import { riskColor, formatDate } from '../utils/helpers.js';

export function renderInventory(devices) {

    const container = document.querySelector('#device-table');

    const table = document.createElement('table');

    const headers = [
        'IP Address',
        'MAC Address',
        'Hostname',
        'Type',
        'Status',
        'Risk Score',
        'Last Seen'
    ];

    const thead = table.createTHead();
    const headerRow = thead.insertRow();

    headers.forEach(header => {
        const th = document.createElement('th');
        th.textContent = header;
        headerRow.appendChild(th);
    });

    const tbody = table.createTBody();

    devices.forEach(device => {

        const row = tbody.insertRow();

        const values = [
            device.ip_address,
            device.mac_address || 'Unknown',
            device.hostname,
            device.device_type,
            device.status,
            `${device.risk_score}/100`,
            formatDate(device.last_seen)
        ];

        values.forEach((value, index) => {

            const cell = row.insertCell();
            cell.textContent = value;

            if (index === 5) {
                cell.style.color = riskColor(device.risk_score);
            }

            if (index === 4) {
                cell.style.color = device.status === 'online'
                    ? '#4ade80'
                    : '#94a3b8';
            }

        });

    });

    container.replaceChildren(table);
}