export function connectWebSocket(onUpdate) {

    let socket;
    let reconnectTimer;
    let closed = false;

    function connect() {

        const protocol =
            window.location.protocol === 'https:'
                ? 'wss:'
                : 'ws:';

        socket = new WebSocket(
            `${protocol}//${window.location.host}` +
            '/api/v1/monitoring/ws'
        );

        socket.onopen = () => {

            console.log('NETSIGHT WebSocket connected');

        };

        socket.onmessage = event => {

            try {

                const data = JSON.parse(event.data);

                if (data.type === 'network_update') {
                    onUpdate(data);
                }

            } catch (error) {

                console.error(
                    'Invalid WebSocket message', error
                );

            }
        };

        socket.onclose = () => {

            if (!closed) {

                reconnectTimer = setTimeout(
                    connect, 5000
                );

            }
        };

        socket.onerror = () => {
            socket.close();
        };
    }

    connect();

    return () => {

        closed = true;

        clearTimeout(reconnectTimer);

        socket?.close();
    };
}