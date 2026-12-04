export function riskColor(score) {
    if (score >= 60) return '#f87171';
    if (score >= 40) return '#fb923c';
    if (score >= 20) return '#fbbf24';
    return '#4ade80';
}

export function formatDate(value) {
    if (!value) return 'Unknown';

    const utcValue = /Z$|[+-]\d{2}:\d{2}$/.test(value)
        ? value
        : `${value}Z`;

    return new Date(utcValue).toLocaleString();
}