<template>
  <div class="relative w-full h-full flex items-center justify-center overflow-hidden">
    <transition-group name="slide" tag="div" class="w-full h-full">
      <div
        v-if="slides.length"
        :key="current"
        class="absolute inset-0 flex flex-col items-center justify-center text-center text-white px-8"
      >
        <h2 class="text-4xl md:text-5xl font-bold mb-3 drop-shadow-lg">
          {{ slides[current].title }}
        </h2>
        <p class="text-lg md:text-xl opacity-90 leading-relaxed max-w-lg mx-auto">
          {{ slides[current].description }}
        </p>
      </div>
    </transition-group>
  </div>
</template>

<script>
export default {
  name: "Carousel",
  props: {
    slides: {
      type: Array,
      required: true,
    },
    interval: {
      type: Number,
      default: 4000,
    },
  },
  data() {
    return {
      current: 0,
      timer: null,
    };
  },
  mounted() {
    this.startAutoSlide();
  },
  beforeUnmount() {
    clearInterval(this.timer);
  },
  methods: {
    startAutoSlide() {
      this.timer = setInterval(() => {
        this.current = (this.current + 1) % this.slides.length;
      }, this.interval);
    },
  },
};
</script>

<style>
.slide-enter-active,
.slide-leave-active {
  transition: all 1s ease;
  position: absolute;
  width: 100%;
  height: 100%;
}

.slide-enter-from {
  opacity: 0;
  transform: translateX(100%);
}
.slide-leave-to {
  opacity: 0;
  transform: translateX(-100%);
}
</style>
