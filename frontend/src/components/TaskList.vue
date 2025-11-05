<template>
  <div
    ref="scrollContainer"
    class="bg-white rounded-xl p-6 shadow-md flex flex-col h-full max-h-[70vh] md:max-h-[75vh]"
  >
    <div class="flex justify-between items-center mb-4 flex-shrink-0">
      <h2 class="text-lg font-semibold text-gray-700">Mis tareas</h2>
      <span
        class="bg-blue-100 text-blue-600 text-xs font-medium px-3 py-1 rounded-full"
      >
        {{ tasks.length }} tareas
      </span>
    </div>

    <div
      class="overflow-y-auto pr-2 scrollbar-thin scrollbar-thumb-gray-300 scrollbar-track-transparent"
    >
      <ul class="space-y-2">
        <li
          v-for="task in orderedTasks"
          :key="task.id"
          class="flex justify-between items-center p-4 border border-gray-200 rounded-xl hover:shadow-sm hover:bg-gray-50 transition-all duration-200 group"
        >
          <div class="flex flex-col">
            <p
              :class="{
                'line-through text-gray-400': task.completed,
                'text-gray-700 font-medium': !task.completed,
              }"
            >
              {{ task.title }}
            </p>
            <small class="text-gray-500">{{ task.description }}</small>
          </div>

          <div class="flex gap-2 flex-shrink-0 opacity-90 group-hover:opacity-100">
            <button
              @click="$emit('toggle-complete', task)"
              :class="[task.completed
                  ? 'bg-gray-200 text-gray-600 hover:bg-gray-300'
                  : 'bg-green-100 text-green-700 hover:bg-green-200',
                'px-2 py-1 rounded-lg text-sm font-semibold transition-all duration-200']"
            >
              <span v-if="!task.completed">✔ Hecha</span>
              <span v-else>↺ Reabrir</span>
            </button>

            <button
              @click="$emit('delete-task', task)"
              class="px-2 py-1 rounded-lg text-sm font-semibold bg-red-100 text-red-600 hover:bg-red-200 transition-all duration-200"
            >
              🗑 Eliminar
            </button>
          </div>
        </li>

        <li
          v-if="!tasks.length"
          class="text-gray-500 text-center py-6 italic border rounded-lg"
        >
          No tienes tareas registradas.
        </li>
      </ul>
    </div>
  </div>
</template>

<script>
export default {
  name: "TaskList",
  props: { tasks: Array },
  computed: {
    orderedTasks() {
      return [...(this.tasks || [])].sort((a, b) => b.id - a.id);
    },
  },
  watch: {
    tasks: {
      deep: true,
      handler() {
        this.$nextTick(() => {
          const el = this.$refs.scrollContainer?.querySelector(".overflow-y-auto");
          if (el) el.scrollTo({ top: 0, behavior: "smooth" });
        });
      },
    },
  },
};
</script>
