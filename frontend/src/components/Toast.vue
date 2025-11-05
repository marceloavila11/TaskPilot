<template>
  <transition name="slide-fade">
    <div v-if="visible" :class="[
      'fixed top-5 right-5 px-4 py-3 rounded-lg shadow-lg text-white text-sm font-medium z-50',
      type === 'success' ? 'bg-green-600' :
        type === 'error' ? 'bg-red-600' :
          'bg-gray-700'
    ]">
      {{ message }}
    </div>
  </transition>
</template>

<script>
export default {
  name: "Toast",
  data() {
    return {
      visible: false,
      message: "",
      type: "info",
    };
  },
  methods: {
    show(msg, kind = "info", duration = 2500) {
      let text = msg;

      if (typeof msg === "object" && msg !== null) {
        text = msg.msg || msg.message || msg.detail || JSON.stringify(msg);
      }

      if (typeof text === "string") {
        const trimmed = text.trim();
        if (
          (trimmed.startsWith("{") && trimmed.endsWith("}")) ||
          (trimmed.startsWith("[") && trimmed.endsWith("]"))
        ) {
          try {
            const parsed = JSON.parse(trimmed);
            text =
              parsed.msg ||
              parsed.message ||
              parsed.detail ||
              parsed.error ||
              trimmed;
          } catch {
            text = trimmed;
          }
        }
      }

      try {
        text = decodeURIComponent(escape(text));
      } catch {
      }

      this.message = text;
      this.type = kind;
      this.visible = true;
      setTimeout(() => (this.visible = false), duration);
    },
  },
};
</script>

<style scoped>
.slide-fade-enter-active,
.slide-fade-leave-active {
  transition: all 0.4s ease;
}

.slide-fade-enter-from {
  opacity: 0;
  transform: translateY(-20px);
}

.slide-fade-leave-to {
  opacity: 0;
  transform: translateY(-20px);
}
</style>
