<template>
    <div
        class="bg-white rounded-xl p-6 shadow-md relative overflow-hidden flex flex-col items-center transition-all duration-300 hover:shadow-lg">
        <h2 class="text-lg font-semibold text-gray-700 mb-5 z-10">Nueva tarea</h2>

        <form @submit.prevent="handleSubmit" class="space-y-4 w-full z-10 transition-all duration-300">
            <div>
                <input v-model="title" type="text" placeholder="Título de la tarea" required
                    class="w-full border border-gray-300 rounded-lg px-4 py-2.5 text-gray-700 focus:ring-2 focus:ring-blue-500 outline-none placeholder-gray-400 transition-all duration-200" />
            </div>

            <div>
                <textarea v-model="description" placeholder="Descripción (opcional)" rows="4" @input="autoResize"
                    class="w-full border border-gray-300 rounded-lg px-4 py-2.5 text-gray-700 focus:ring-2 focus:ring-blue-500 outline-none placeholder-gray-400 transition-all duration-200 overflow-hidden resize-none"></textarea>

            </div>

            <button type="submit" :disabled="loading"
                class="w-full bg-blue-600 text-white font-semibold py-2.5 rounded-lg shadow-sm hover:bg-blue-700 active:scale-[0.98] transition-all duration-200 flex items-center justify-center gap-2 disabled:opacity-60">
                <span v-if="!loading">➕ Crear tarea</span>
                <span v-else class="flex items-center gap-2">
                    <svg class="animate-spin h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none"
                        viewBox="0 0 24 24">
                        <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4">
                        </circle>
                        <path class="opacity-75" fill="currentColor"
                            d="M4 12a8 8 0 018-8v4l3.5-3.5L12 0v4a8 8 0 100 16v-4l3.5 3.5L12 24v-4a8 8 0 01-8-8z">
                        </path>
                    </svg>
                    Creando...
                </span>
            </button>
        </form>

        <div class="absolute inset-0 bg-gradient-to-br from-blue-500 to-indigo-600 opacity-10 animate-gradient-move">
        </div>
    </div>
</template>

<script>
import { createTask } from "../api/api";

export default {
    name: "TaskForm",
    data() {
        return {
            title: "",
            description: "",
            loading: false,
        };
    },
    methods: {
        async handleSubmit() {
            if (!this.title.trim()) return;
            this.loading = true;
            try {
                await createTask({
                    title: this.title,
                    description: this.description,
                });
                this.$emit("task-created");
                this.title = "";
                this.description = "";
            } catch (err) {
                console.error("Error al crear tarea:", err);
            } finally {
                this.loading = false;
            }
        },
    },
};
</script>

<style scoped>
@keyframes gradient-move {
    0% {
        transform: translate(0, 0);
    }

    50% {
        transform: translate(10px, 10px);
    }

    100% {
        transform: translate(0, 0);
    }
}

.animate-gradient-move {
    animation: gradient-move 6s ease-in-out infinite;
}
</style>
