<template>
  <div class="min-h-screen flex flex-col bg-gray-400">
    <Navbar />

    <main class="flex-1 p-4 md:p-8">
      <div class="grid grid-cols-1 md:grid-cols-3 gap-6 max-w-7xl mx-auto">
        <div class="flex flex-col gap-6 md:col-span-1">
          <TaskForm @task-created="loadTasks" />
          <TaskStats :tasks="tasks" />
        </div>

        <div class="md:col-span-2">
          <TaskList
            :tasks="tasks"
            @toggle-complete="toggleComplete"
            @delete-task="deleteTask"
          />
        </div>
      </div>
    </main>

    <Footer />
  </div>
</template>

<script>
import Navbar from "../components/Navbar.vue";
import Footer from "../components/Footer.vue";
import TaskForm from "../components/TaskForm.vue";
import TaskStats from "../components/TaskStats.vue";
import TaskList from "../components/TaskList.vue";
import { getTasks, updateTask, deleteTask as removeTask } from "../api/api";

export default {
  name: "Dashboard",
  components: {
    Navbar,
    Footer,
    TaskForm,
    TaskStats,
    TaskList,
  },
  data() {
    return {
      tasks: [],
    };
  },
  methods: {
    async loadTasks() {
      try {
        this.tasks = await getTasks();
      } catch (err) {
        console.error("Error al cargar tareas:", err);
      }
    },
    async toggleComplete(task) {
      try {
        await updateTask(task.id, { completed: !task.completed });
        this.loadTasks();
      } catch (err) {
        console.error("Error al actualizar tarea:", err);
      }
    },
    async deleteTask(task) {
      try {
        await removeTask(task.id);
        this.loadTasks();
      } catch (err) {
        console.error("Error al eliminar tarea:", err);
      }
    },
  },
  mounted() {
    this.loadTasks();
  },
};
</script>
