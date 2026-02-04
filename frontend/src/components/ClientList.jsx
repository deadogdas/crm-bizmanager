import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { clientsAPI } from "../services/api";

function ClientList() {
  const [clients, setClients] = useState([]);
  const [loading, setLoading] = useState(true);
  const [showForm, setShowForm] = useState(false);
  const [formData, setFormData] = useState({
    name: "",
    email: "",
    phone: "",
    company: "",
  });
  const navigate = useNavigate();

  useEffect(() => {
    loadClients();
  }, []);

  const loadClients = async () => {
    try {
      const response = await clientsAPI.getAll();
      setClients(response.data);
    } catch (err) {
      console.error("Ошибка загрузки клиентов:", err);
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await clientsAPI.create(formData);
      setShowForm(false);
      setFormData({ name: "", email: "", phone: "", company: "" });
      loadClients();
      alert("Клиент успешно создан!");
    } catch (err) {
      alert(
        "Ошибка создания клиента: " +
          (err.response?.data?.detail || "Неизвестная ошибка"),
      );
    }
  };

  const handleDelete = async (id) => {
    if (!window.confirm("Удалить клиента?")) return;
    try {
      await clientsAPI.delete(id);
      loadClients();
      alert("Клиент удалён!");
    } catch (err) {
      alert(
        "Ошибка удаления: " +
          (err.response?.data?.detail || "Неизвестная ошибка"),
      );
    }
  };

  const handleLogout = () => {
    localStorage.removeItem("token");
    navigate("/");
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-2xl">Загрузка...</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-100">
      {/* Навигация */}
      <nav className="bg-white shadow-md">
        <div className="container mx-auto px-4 py-4 flex justify-between items-center">
          <h1 className="text-2xl font-bold text-blue-600">
            🚀 CRM BizManager
          </h1>
          <div className="space-x-4">
            <button
              onClick={() => navigate("/dashboard")}
              className="px-4 py-2 text-gray-700 hover:text-blue-600"
            >
              Главная
            </button>
            <button
              onClick={() => navigate("/clients")}
              className="px-4 py-2 text-blue-600 font-semibold"
            >
              Клиенты
            </button>
            <button
              onClick={handleLogout}
              className="px-4 py-2 bg-red-500 text-white rounded hover:bg-red-600"
            >
              Выход
            </button>
          </div>
        </div>
      </nav>

      {/* Контент */}
      <div className="container mx-auto px-4 py-8">
        <div className="flex justify-between items-center mb-6">
          <h2 className="text-3xl font-bold">👥 Клиенты</h2>
          <button
            onClick={() => setShowForm(!showForm)}
            className="px-6 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition"
          >
            {showForm ? "❌ Отмена" : "➕ Добавить клиента"}
          </button>
        </div>

        {/* Форма создания */}
        {showForm && (
          <div className="bg-white rounded-lg shadow-lg p-6 mb-6">
            <h3 className="text-xl font-bold mb-4">Новый клиент</h3>
            <form
              onSubmit={handleSubmit}
              className="grid grid-cols-1 md:grid-cols-2 gap-4"
            >
              <input
                type="text"
                placeholder="Имя клиента *"
                className="px-4 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500"
                value={formData.name}
                onChange={(e) =>
                  setFormData({ ...formData, name: e.target.value })
                }
                required
              />
              <input
                type="email"
                placeholder="Email *"
                className="px-4 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500"
                value={formData.email}
                onChange={(e) =>
                  setFormData({ ...formData, email: e.target.value })
                }
                required
              />
              <input
                type="tel"
                placeholder="Телефон"
                className="px-4 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500"
                value={formData.phone}
                onChange={(e) =>
                  setFormData({ ...formData, phone: e.target.value })
                }
              />
              <input
                type="text"
                placeholder="Компания"
                className="px-4 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500"
                value={formData.company}
                onChange={(e) =>
                  setFormData({ ...formData, company: e.target.value })
                }
              />
              <button
                type="submit"
                className="md:col-span-2 bg-green-600 text-white py-2 rounded-lg hover:bg-green-700 transition"
              >
                ✅ Создать
              </button>
            </form>
          </div>
        )}

        {/* Список клиентов */}
        {clients.length === 0 ? (
          <div className="bg-white rounded-lg shadow p-8 text-center text-gray-500">
            Нет клиентов. Добавьте первого!
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {clients.map((client) => (
              <div
                key={client.id}
                className="bg-white rounded-lg shadow-md p-6 hover:shadow-xl transition"
              >
                <div className="flex justify-between items-start mb-4">
                  <h3 className="text-xl font-bold text-gray-800">
                    {client.name}
                  </h3>
                  <button
                    onClick={() => handleDelete(client.id)}
                    className="text-red-500 hover:text-red-700"
                  >
                    🗑️
                  </button>
                </div>
                <div className="space-y-2 text-gray-600">
                  <p>📧 {client.email}</p>
                  {client.phone && <p>📱 {client.phone}</p>}
                  {client.company && <p>🏢 {client.company}</p>}
                </div>
                <div className="mt-4 text-sm text-gray-400">
                  Создан:{" "}
                  {new Date(client.created_at).toLocaleDateString("ru-RU")}
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

export default ClientList;
