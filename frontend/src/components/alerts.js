import { formatDate, riskColor } from '../utils/helpers.js';

export function renderAlerts(events) {

    const container = document.querySelector('#security-events');

    container.replaceChildren();

    if (!events.length) {
        container.textContent = 'No security events recorded.';
        return;
    }

    events.forEach(event => {

        const card = document.createElement('div');
        card.className = 'event';
        card.style.borderLeftColor = riskColor(event.risk_score);

        const title = document.createElement('strong');
        title.textContent = event.event_type.replaceAll('_', ' ');

        const description = document.createElement('p');
        description.textContent = event.description;

        const metadata = document.createElement('small');

        metadata.textContent =
            `Device #${event.device_id} | ` +
            `${event.severity.toUpperCase()} | ` +
            `Risk: ${event.risk_score}/100 | ` +
            formatDate(event.timestamp);

        card.append(title, description, metadata);
        container.appendChild(card);

    });
}