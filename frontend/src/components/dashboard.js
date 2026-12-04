export function renderDashboard() {
    return `
        <aside class="sidebar">
            <div class="brand">NET<span>SIGHT</span></div>
            <p class="subtitle">Security Intelligence</p>

            <nav>
                <a href="#overview">Overview</a>
                <a href="#topology">Network Topology</a>
                <a href="#inventory">Device Inventory</a>
                <a href="#alerts">Security Events</a>
            </nav>

            <div class="sidebar-footer">
                NETSIGHT v0.1.0
            </div>
        </aside>

        <main class="main-content">

            <header id="overview">
                <div>
                    <h1>Network Intelligence</h1>
                    <p>Network monitoring and risk assessment</p>
                </div>

                <span id="system-status" class="status">
                    Connecting...
                </span>
            </header>

            <section class="metrics">
                <div class="metric">
                    <p>Total Devices</p>
                    <h2 id="total-devices">--</h2>
                </div>

                <div class="metric">
                    <p>Online Devices</p>
                    <h2 id="online-devices">--</h2>
                </div>

                <div class="metric">
                    <p>Average Risk</p>
                    <h2 id="average-risk">--</h2>
                </div>

                <div class="metric">
                    <p>Security Events</p>
                    <h2 id="total-alerts">--</h2>
                </div>
            </section>

            <section class="panel controls">
                <input id="network-input"
                    placeholder="Enter authorized network CIDR"
                    aria-label="Authorized network subnet">

                <button id="scan-btn">Discover Network</button>
                <button id="assess-btn">Assess Risk</button>
                <button id="refresh-btn">Refresh</button>

                <p id="operation-status" role="status"></p>
            </section>

            <section class="panel" id="topology">
                <h2>3D Network Topology</h2>
                <p>Drag to rotate · Scroll to zoom · Click a device</p>

                <div id="network-canvas"></div>

                <div class="legend">
                    <span class="cyan">● Gateway</span>
                    <span class="green">● Informational</span>
                    <span class="yellow">● Low Risk</span>
                    <span class="orange">● Medium Risk</span>
                    <span class="red">● High / Critical Risk</span>
                </div>

                <div id="device-details">
                    Select a network device to inspect it.
                </div>
            </section>

            <section class="panel" id="inventory">
                <h2>Device Inventory</h2>
                <div class="table-wrapper" id="device-table"></div>
            </section>

            <section class="panel" id="alerts">
                <h2>Security Events</h2>
                <div id="security-events"></div>
            </section>

        </main>
    `;
}