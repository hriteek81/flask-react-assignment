import { useEffect, useState } from "react";

const API = "http://127.0.0.1:5000/api/tasks";

function App() {
  const [tasks, setTasks] = useState([]);
  const [title, setTitle] = useState("");
  const [editId, setEditId] = useState(null);

  // Load tasks
  const loadTasks = async () => {
    const res = await fetch(API);
    const data = await res.json();
    setTasks(data);
  };

  useEffect(() => {
    loadTasks();
  }, []);

  // Add or Update task
  const saveTask = async () => {
    if (!title.trim()) return;

    if (editId) {
      await fetch(`${API}/${editId}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title }),
      });
      setEditId(null);
    } else {
      await fetch(API, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title }),
      });
    }

    setTitle("");
    loadTasks();
  };

  // Delete task
  const deleteTask = async (id) => {
    await fetch(`${API}/${id}`, { method: "DELETE" });
    loadTasks();
  };

  // Edit task
  const editTask = (task) => {
    setEditId(task.id);
    setTitle(task.title);
  };

  return (
    <div style={{ padding: "30px", fontFamily: "Arial" }}>
      <h2>Task Manager (Frontend)</h2>

      <input
        value={title}
        onChange={(e) => setTitle(e.target.value)}
        placeholder="Task title"
      />
      <button onClick={saveTask}>
        {editId ? "Update Task" : "Add Task"}
      </button>

      <ul>
        {tasks.map((t) => (
          <li key={t.id}>
            {t.title}
            <button onClick={() => editTask(t)}>Edit</button>
            <button onClick={() => deleteTask(t.id)}>Delete</button>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default App;
