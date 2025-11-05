<template>
  <div class="flex flex-col md:flex-row min-h-[100dvh] overflow-hidden transition-all duration-700" :class="mode === 'register'
    ? 'bg-gradient-to-br from-pink-500 to-rose-700'
    : 'bg-gradient-to-br from-blue-600 to-indigo-800'">

    <transition name="slide-form" mode="out-in">
      <div :key="mode" class="flex flex-1 items-center justify-center p-6 md:p-10 transition-all duration-700"
        :class="mode === 'register' ? 'md:order-2' : 'md:order-1'">
        <div
          class="bg-white w-full max-w-md rounded-2xl shadow-2xl px-8 py-10 md:px-10 md:py-12 transform transition-all duration-700"
          :class="mode === 'register' ? 'translate-x-5 md:translate-x-16' : '-translate-x-5 md:-translate-x-16'">

          <h1 class="text-3xl md:text-4xl font-extrabold text-blue-600 text-center mb-2 tracking-tight">
            TaskPilot
          </h1>
          <p class="text-gray-600 text-center mb-8 text-base md:text-lg">
            {{ mode === 'login' ? 'Iniciar sesión' : 'Crear cuenta' }}
          </p>

          <form @submit.prevent="handleSubmit" class="space-y-5">
            <input v-model="username" type="text" placeholder="Usuario" required
              class="w-full border border-gray-300 rounded-lg px-4 py-2.5 text-gray-700 focus:ring-2 focus:ring-blue-500 outline-none" />
            <input v-model="password" type="password" placeholder="Contraseña" required
              class="w-full border border-gray-300 rounded-lg px-4 py-2.5 text-gray-700 focus:ring-2 focus:ring-blue-500 outline-none" />

            <button type="submit" class="w-full text-white font-semibold py-2.5 rounded-lg transition-all" :class="mode === 'register'
              ? 'bg-pink-600 hover:bg-pink-700'
              : 'bg-blue-600 hover:bg-blue-700'">
              {{ mode === 'login' ? 'Entrar' : 'Registrar' }}
            </button>
          </form>

          <p class="text-sm text-center text-gray-600 mt-6">
            <a href="#" @click.prevent="toggleMode" class="text-blue-600 hover:text-blue-800 font-medium">
              {{
                mode === 'login'
                  ? '¿No tienes cuenta? Crear una'
                  : '¿Ya tienes cuenta? Inicia sesión'
              }}
            </a>
          </p>
        </div>
      </div>
    </transition>

    <transition name="slide-carousel" mode="out-in">
      <div :key="mode"
        class="hidden md:flex flex-1 items-center justify-center p-10 text-white transition-all duration-700"
        :class="mode === 'register' ? 'order-1' : 'order-2'">
        <Carousel :slides="slides" />
      </div>
    </transition>

    <Toast ref="toast" />
  </div>
</template>

<script>
import Carousel from "../components/Carousel.vue";
import Toast from "../components/Toast.vue";
import { loginUser, registerUser } from "../api/api";

export default {
  name: "Login",
  components: { Carousel, Toast },
  data() {
    return {
      username: "",
      password: "",
      mode: "login",
      slides: [
        { title: "Planifica tu día", description: "Organiza tus tareas diarias con claridad y eficiencia." },
        { title: "Colabora fácil", description: "Comparte proyectos y mantén a tu equipo sincronizado." },
        { title: "Mide tu progreso", description: "Visualiza estadísticas y mejora tu productividad." },
        { title: "Todo en la nube", description: "Accede a tus datos desde cualquier lugar, con total seguridad." },
        { title: "Automatiza", description: "Deja que la IA prediga tus prioridades y ahorra tiempo." },
      ],
    };
  },
  methods: {
    toggleMode() {
      this.mode = this.mode === "login" ? "register" : "login";
    },
    async handleSubmit() {
      if (!this.username || !this.password) {
        this.$refs.toast.show("Completa todos los campos.", "error");
        return;
      }

      try {
        if (this.mode === "login") {
          const data = await loginUser({ username: this.username, password: this.password });
          localStorage.setItem("token", data.token);
          localStorage.setItem("username", data.username);
          this.$refs.toast.show("Inicio de sesión exitoso.", "success");
          setTimeout(() => this.$router.push("/dashboard"), 1000);
        } else {
          await registerUser({ username: this.username, password: this.password });
          this.$refs.toast.show("Usuario registrado correctamente.", "success");
          this.toggleMode();
        }
      } catch (err) {
        const errorMsg =
          err?.response?.data?.msg || err?.msg || err?.message || "Error inesperado.";
        this.$refs.toast.show(errorMsg, "error");
      }

    },
  },
};
</script>

<style scoped>
.slide-form-enter-active,
.slide-form-leave-active,
.slide-carousel-enter-active,
.slide-carousel-leave-active {
  transition: all 0.6s ease;
}

.slide-form-enter-from {
  transform: translateX(50%);
  opacity: 0;
}

.slide-form-leave-to {
  transform: translateX(-50%);
  opacity: 0;
}

.slide-carousel-enter-from {
  transform: translateX(-50%);
  opacity: 0;
}

.slide-carousel-leave-to {
  transform: translateX(50%);
  opacity: 0;
}

@media (max-width: 767.98px) {

  .slide-form-enter-from,
  .slide-form-leave-to,
  .slide-carousel-enter-from,
  .slide-carousel-leave-to {
    transform: none !important;
    opacity: 0;
  }
}
</style>
