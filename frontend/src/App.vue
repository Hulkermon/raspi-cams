<script setup>
import { ref } from 'vue'
import CameraFeed from './components/CameraFeed.vue'

const newCameraUrl = ref('http://192.168.178.130:5000/video_feed')
const cameras = ref([])

function addCamera() {
  if (newCameraUrl.value) {
    cameras.value.push(newCameraUrl.value)
    // Keep the input value for easy re-adding or modification
  }
}

function removeCamera(index) {
  cameras.value.splice(index, 1)
}
</script>

<template>
  <div class="container">
    <h1>Raspberry Pi Camera Dashboard</h1>
    
    <div class="controls">
      <input 
        v-model="newCameraUrl" 
        placeholder="Enter Camera Stream URL" 
        type="text"
        @keyup.enter="addCamera"
      />
      <button @click="addCamera">Add Camera</button>
    </div>

    <div class="grid">
      <div v-for="(url, index) in cameras" :key="index" class="camera-wrapper">
        <div class="camera-header">
          <button class="remove-btn" @click="removeCamera(index)">×</button>
        </div>
        <CameraFeed :src="url" />
      </div>
      <div v-if="cameras.length === 0" class="empty-state">
        <p>No cameras added. Enter a URL above to start.</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.container {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 1rem;
  width: 100%;
  height: 100vh; /* Full viewport height */
  box-sizing: border-box;
  overflow: hidden; /* Prevent body scroll */
}

h1 {
  margin-bottom: 2rem;
}

.controls {
  margin-bottom: 2rem;
  display: flex;
  gap: 1rem;
}

input {
  padding: 0.5rem;
  width: 300px;
  border-radius: 4px;
  border: 1px solid #666;
  background: #333;
  color: white;
}

button {
  padding: 0.5rem 1rem;
  cursor: pointer;
}

.grid {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
  justify-content: center;
  width: 100%;
  overflow-y: auto;
  flex: 1;
}

.camera-wrapper {
  position: relative;
  background: #222;
  padding: 0.5rem;
  border-radius: 8px;
  flex: 1 1 300px; /* Grow, shrink, base width */
  max-width: 600px; /* Prevent them from getting too huge */
  min-width: 250px;
}

.camera-header {
  display: flex;
  justify-content: flex-end;
  margin-bottom: 0.5rem;
}

.remove-btn {
  background: #ff4444;
  color: white;
  border: none;
  border-radius: 4px;
  padding: 0.2rem 0.6rem;
  font-size: 1.2rem;
  line-height: 1;
}

.empty-state {
  color: #888;
  font-style: italic;
}
</style>
