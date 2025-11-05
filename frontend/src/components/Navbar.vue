<template>
  <nav class="bg-blue-600 text-white shadow-md">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex justify-between items-center h-14">
        <div class="flex items-center gap-2">
          <span class="text-2xl">📁</span>
          <h1 class="text-lg font-semibold tracking-wide">TaskPilot</h1>
        </div>

        <div class="flex items-center gap-3">
          <span v-if="username" class="hidden sm:block text-sm">
            Hola, <strong>{{ username }}</strong>
          </span>

          <button
            @click="logout"
            class="bg-white text-blue-600 font-semibold px-3 py-1.5 rounded-lg hover:bg-blue-50 transition-all text-sm"
          >
            Salir
          </button>
        </div>
      </div>
    </div>
  </nav>
</template>

<script>
export default {
  name: "Navbar",
  data() {
    return {
      username: localStorage.getItem("username") || "",
    };
  },
  methods: {
    logout() {
      localStorage.removeItem("token");
      localStorage.removeItem("username");
      this.$router.push("/login");
    },
  },
};
</script>
