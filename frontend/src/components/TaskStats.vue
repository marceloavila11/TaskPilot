<template>
  <div
    class="bg-white rounded-xl p-6 shadow-md flex flex-col items-center justify-center text-center relative overflow-hidden"
  >
    <h2 class="text-lg font-semibold text-gray-700 mb-4 z-10">Estadísticas</h2>

    <div class="flex justify-between items-center w-full mb-6 text-gray-600 z-10">
      <p>
        Total: <span class="font-semibold text-gray-800">{{ total }}</span>
      </p>
      <p>
        Completadas:
        <span class="font-semibold text-green-600">{{ completed }}</span>
      </p>
    </div>

    <div class="w-full bg-gray-200 rounded-full h-3 mb-2 z-10">
      <div
        class="bg-gradient-to-r from-green-400 to-green-600 h-3 rounded-full transition-all duration-700 ease-out"
        :style="{ width: progress + '%' }"
      ></div>
    </div>
    <p class="text-sm text-gray-500 z-10">
      {{ progress.toFixed(0) }}% completado
    </p>

    <div
      class="absolute inset-0 opacity-10 bg-gradient-to-br from-green-400 to-blue-500 animate-pulse-slow"
    ></div>
  </div>
</template>

<script>
export default {
  name: "TaskStats",
  props: { tasks: Array },
  computed: {
    total() {
      return this.tasks.length;
    },
    completed() {
      return this.tasks.filter((t) => t.completed).length;
    },
    progress() {
      return this.total ? (this.completed / this.total) * 100 : 0;
    },
  },
};
</script>

<style scoped>
@keyframes pulse-slow {
  0% {
    opacity: 0.1;
    transform: scale(1);
  }
  50% {
    opacity: 0.25;
    transform: scale(1.05);
  }
  100% {
    opacity: 0.1;
    transform: scale(1);
  }
}
.animate-pulse-slow {
  animation: pulse-slow 6s ease-in-out infinite;
}
</style>
