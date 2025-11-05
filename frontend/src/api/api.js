const API_URL = import.meta.env.VITE_API_URL || "http://127.0.0.1:5000";

async function request(endpoint, method = "GET", data = null, auth = true) {
  const headers = { "Content-Type": "application/json" };
  const token = localStorage.getItem("token");
  if (auth && token) headers["Authorization"] = `Bearer ${token}`;

  const options = { method, headers };
  if (data) options.body = JSON.stringify(data);

  const res = await fetch(`${API_URL}${endpoint}`, options);

  if (!res.ok) {
    const raw = await res.text();
    try {
      const json = JSON.parse(raw);
      const msg =
        json.msg || json.message || json.detail || json.error || "Error en la solicitud";
      throw new Error(msg);
    } catch {
      throw new Error(raw || "Error en la solicitud");
    }
  }

  return await res.json();
}

export const loginUser = (data) => request("/auth/login", "POST", data, false);
export const registerUser = (data) => request("/auth/register", "POST", data, false);

export const getTasks = () => request("/tasks/");
export const createTask = (data) => request("/tasks/", "POST", data);
export const updateTask = (id, data) => request(`/tasks/${id}`, "PUT", data);
export const deleteTask = (id) => request(`/tasks/${id}`, "DELETE");
