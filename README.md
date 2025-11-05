# 🚀 TaskPilot

**TaskPilot** es una aplicación full-stack desarrollada con **Vue 3 + Vite** en el frontend y **Flask + SQLite** en el backend.  
Permite crear, visualizar y gestionar tareas personales de forma moderna, intuitiva y segura.

---

## 🧠 Características principales

### 🔹 Frontend (Vue 3 + TailwindCSS)
- UI limpia y responsiva con **TailwindCSS**.  
- Componentes reutilizables (Login, Dashboard, Estadísticas, etc.).  
- Integración directa con la API Flask mediante `fetch`.  
- Control de sesión con JWT y almacenamiento local.

### 🔹 Backend (Flask)
- API RESTful modular con **Blueprints**.  
- Autenticación con **Flask-JWT-Extended**.  
- Base de datos **SQLite** mediante SQLAlchemy.  
- Gestión de usuarios y tareas con endpoints CRUD.

---

## ⚙️ Estructura del proyecto

```

TaskPilot/
├── backend/
│   ├── app.py
│   ├── models.py
│   ├── routes/
│   │   ├── auth.py
│   │   └── tasks.py
│   ├── instance/
│   │   └── database.db
│   ├── requirements.txt
│   └── .env
│
└── frontend/
├── index.html
├── vite.config.js
├── package.json
└── src/
├── api/
├── components/
├── views/
└── main.js

````

---

## 🧩 Configuración

### 🔸 Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
flask run
````

**Variables de entorno (`.env`):**

```bash
FLASK_ENV=development
JWT_SECRET_KEY=super_secret_key
DATABASE_URL=sqlite:///instance/database.db
```

---

### 🔸 Frontend

```bash
cd frontend
npm install
npm run dev
```

El servidor de desarrollo se ejecutará en:

```
http://localhost:5173
```

---

## 🔐 Endpoints principales

| Método | Ruta           | Descripción                |
| ------ | -------------- | -------------------------- |
| POST   | /auth/register | Crear un nuevo usuario     |
| POST   | /auth/login    | Iniciar sesión (JWT)       |
| GET    | /tasks/        | Obtener tareas del usuario |
| POST   | /tasks/        | Crear nueva tarea          |
| PUT    | /tasks/<id>    | Actualizar tarea existente |
| DELETE | /tasks/<id>    | Eliminar tarea             |

---

## 🧠 Autor

👤 **Marcelo Avila**
💼 *Ingeniero en Ciencias de la Computación*
🔗 [LinkedIn](https://www.linkedin.com/in/marceloavila11/)
📧 *[Correo](mailto:marcelo11avila@gmail.com)*

---

## 📜 Licencia

Este proyecto se distribuye bajo la licencia **MIT**.

