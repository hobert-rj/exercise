import './style.css'
import * as THREE from 'three'

// Canvas
const canvas = document.querySelector('canvas.my-webGL')

// Sizes
const sizes = {
    width: 500,
    height: 600
}

// Scene
const scene = new THREE.Scene()

// Object
const cubeGeometry = new THREE.BoxGeometry(1, 2, 1)
const cubeMaterial = new THREE.MeshBasicMaterial({
    color: '#ff0000'
})
const cubeMesh = new THREE.Mesh(cubeGeometry, cubeMaterial)
const cubeMesh2 = new THREE.Mesh(cubeGeometry, cubeMaterial)
scene.add(cubeMesh)
cubeMesh2.position.x = 3
cubeMesh2.position.z = -2
scene.add(cubeMesh2)

// Camera
const camera = new THREE.PerspectiveCamera(75, sizes.width / sizes.height)
camera.position.z = 5
camera.position.x = 1
camera.position.y = 2
scene.add(camera)

// Renderer
const renderer = new THREE.WebGLRenderer({
    canvas: canvas
})
renderer.setSize(sizes.width, sizes.height)
renderer.render(scene, camera)