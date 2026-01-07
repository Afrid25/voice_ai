const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(75, window.innerWidth / window.innerHeight, 0.1, 1000);
const renderer = new THREE.WebGLRenderer();
renderer.setSize(window.innerWidth, window.innerHeight);
document.getElementById('visualizer').appendChild(renderer.domElement);

const geometry = new THREE.SphereGeometry(5, 32, 32);
const material = new THREE.PointsMaterial({ color: 0xff007f, size: 0.1 });
const sphere = new THREE.Points(geometry, material);
scene.add(sphere);

camera.position.z = 10;

function animate() {
    requestAnimationFrame(animate);
    sphere.rotation.x += 0.01;
    sphere.rotation.y += 0.01;
    // Pulse effect
    const scale = 1 + Math.sin(Date.now() * 0.005) * 0.1;
    sphere.scale.set(scale, scale, scale);
    renderer.render(scene, camera);
}

animate();
