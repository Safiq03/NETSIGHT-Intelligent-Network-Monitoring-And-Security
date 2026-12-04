import * as THREE from 'three';

import { OrbitControls } from
    'three/addons/controls/OrbitControls.js';

import { riskColor, formatDate } from '../utils/helpers.js';


export class NetworkTopology {

    constructor(container) {

        this.container = container;

        this.scene = new THREE.Scene();
        this.scene.background = new THREE.Color('#080e1b');

        this.camera = new THREE.PerspectiveCamera(
            55,
            container.clientWidth / container.clientHeight,
            0.1,
            1000
        );

        this.camera.position.set(16, 18, 24);

        this.renderer = new THREE.WebGLRenderer({
            antialias: true
        });

        this.renderer.setPixelRatio(
            Math.min(window.devicePixelRatio, 2)
        );

        this.renderer.setSize(
            container.clientWidth,
            container.clientHeight
        );

        container.appendChild(this.renderer.domElement);

        this.controls = new OrbitControls(
            this.camera,
            this.renderer.domElement
        );

        this.controls.enableDamping = true;
        this.controls.minDistance = 5;
        this.controls.maxDistance = 100;

        this.scene.add(
            new THREE.AmbientLight(0xffffff, 1.5)
        );

        const light = new THREE.DirectionalLight(
            0xffffff, 3
        );

        light.position.set(10, 20, 10);
        this.scene.add(light);

        const grid = new THREE.GridHelper(
            70, 35, 0x164e63, 0x17263b
        );

        grid.position.y = -1.5;
        this.scene.add(grid);

        this.networkGroup = new THREE.Group();
        this.scene.add(this.networkGroup);

        this.nodes = [];

        this.raycaster = new THREE.Raycaster();
        this.pointer = new THREE.Vector2();

        this.renderer.domElement.addEventListener(
            'click',
            event => this.selectDevice(event)
        );

        this.resizeObserver = new ResizeObserver(
            () => this.resize()
        );

        this.resizeObserver.observe(container);

        this.animate();
    }


    createNode(device, position, isGateway = false) {

        const color = isGateway
            ? '#22d3ee'
            : riskColor(device.risk_score);

        const geometry = isGateway
            ? new THREE.BoxGeometry(2, 2, 2)
            : new THREE.IcosahedronGeometry(0.85, 0);

        const material = new THREE.MeshStandardMaterial({
            color,
            emissive: color,
            emissiveIntensity: 0.35,
            metalness: 0.5,
            roughness: 0.3
        });

        const node = new THREE.Mesh(geometry, material);

        node.position.copy(position);
        node.userData.device = device;

        this.networkGroup.add(node);
        this.nodes.push(node);

        const ring = new THREE.Mesh(
            new THREE.TorusGeometry(
                isGateway ? 1.8 : 1.3,
                0.035, 8, 48
            ),
            new THREE.MeshBasicMaterial({ color })
        );

        ring.rotation.x = Math.PI / 2;
        ring.position.copy(position);
        ring.position.y -= 1;

        this.networkGroup.add(ring);

        return node;
    }


    createConnection(start, end) {

        const geometry =
            new THREE.BufferGeometry().setFromPoints([
                start, end
            ]);

        const material = new THREE.LineBasicMaterial({
            color: 0x22d3ee,
            transparent: true,
            opacity: 0.35
        });

        const line = new THREE.Line(geometry, material);

        this.networkGroup.add(line);
    }


    update(devices) {

        this.networkGroup.traverse(object => {
            object.geometry?.dispose();
            object.material?.dispose();
        });

        this.networkGroup.clear();
        this.nodes = [];

        if (!devices.length) return;

        const gateway = devices.find(
            device => device.device_type === 'Router'
        );

        const center = new THREE.Vector3(0, 0, 0);

        if (gateway) {
            this.createNode(gateway, center, true);
        }

        const otherDevices = devices.filter(
            device => device.id !== gateway?.id
        );

        otherDevices.forEach((device, index) => {

            const ringIndex = Math.floor(index / 12);
            const ringCount = Math.min(
                12, otherDevices.length - ringIndex * 12
            );

            const angle =
                ((index % 12) / ringCount) * Math.PI * 2;

            const radius = 8 + ringIndex * 5;

            const position = new THREE.Vector3(
                Math.cos(angle) * radius,
                0,
                Math.sin(angle) * radius
            );

            this.createNode(device, position);

            if (gateway) {
                this.createConnection(center, position);
            }

        });
    }


    selectDevice(event) {

        const rect =
            this.renderer.domElement.getBoundingClientRect();

        this.pointer.x =
            ((event.clientX - rect.left) / rect.width) * 2 - 1;

        this.pointer.y =
            -((event.clientY - rect.top) / rect.height) * 2 + 1;

        this.raycaster.setFromCamera(
            this.pointer,
            this.camera
        );

        const intersections =
            this.raycaster.intersectObjects(this.nodes);

        if (!intersections.length) return;

        const device =
            intersections[0].object.userData.device;

        document.querySelector('#device-details').textContent =
            `IP Address: ${device.ip_address}\n` +
            `MAC Address: ${device.mac_address || 'Unknown'}\n` +
            `Hostname: ${device.hostname}\n` +
            `Device Type: ${device.device_type}\n` +
            `Status: ${device.status}\n` +
            `Risk Score: ${device.risk_score}/100\n` +
            `Last Seen: ${formatDate(device.last_seen)}`;
    }


    resize() {

        const width = this.container.clientWidth;
        const height = this.container.clientHeight;

        if (!width || !height) return;

        this.camera.aspect = width / height;
        this.camera.updateProjectionMatrix();

        this.renderer.setSize(width, height);
    }


    animate() {

        requestAnimationFrame(() => this.animate());

        this.nodes.forEach(node => {
            node.rotation.y += 0.005;
        });

        this.controls.update();

        this.renderer.render(
            this.scene,
            this.camera
        );
    }
}