<script setup>
import { ref } from 'vue'

defineProps({
  src: {
    type: String,
    required: true
  }
})

const isRotated = ref(false)
</script>

<template>
  <div class="camera-feed">
    <div class="feed-container">
      <img :src="src" :class="{ rotated: isRotated }" alt="Live Camera Feed" />
    </div>
    <div class="controls">
      <p class="info">Streaming from: {{ src }}</p>
      <button @click="isRotated = !isRotated">Rotate 180°</button>
    </div>
  </div>
</template>

<style scoped>
.camera-feed {
  border: 1px solid #444;
  padding: 1rem;
  border-radius: 8px;
  background-color: #1a1a1a;
}

.feed-container {
  width: 100%;
  height: auto;
  aspect-ratio: 4/3;
  background-color: #000;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
}

img {
  max-width: 100%;
  max-height: 100%;
  display: block;
}

.info {
  margin-top: 1rem;
  color: #888;
  font-size: 0.9rem;
}

.controls {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: 0.5rem;
}

.rotated {
  transform: rotate(180deg);
}
</style>
