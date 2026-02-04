import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { statsAPI } from "../services/api";

function Dashboard() {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();

  useEffect(() => {
    loadStats();
  }, []);

  const loadStats = async () => {
    try {
      const response = await statsAPI.getStats();
      setStats(response.data);
    } catch (err) {
      console.error("Ошибка загрузки статистики:", err);
    } finally {
      setLoading(false);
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
              className="px-4 py-2 text-gray-700 hover:text-blue-600"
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

      {/* Статистика */}
      <div className="container mx-auto px-4 py-8">
        <h2 className="text-3xl font-bold mb-6">📊 Статистика</h2>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          <div className="bg-white rounded-lg shadow p-6">
            <div className="text-gray-500 text-sm">Пользователей</div>
            <div className="text-3xl font-bold text-blue-600">
              {stats?.total_users || 0}
            </div>
          </div>

          <div className="bg-white rounded-lg shadow p-6">
            <div className="text-gray-500 text-sm">Клиентов</div>
            <div className="text-3xl font-bold text-green-600">
              {stats?.total_clients || 0}
            </div>
          </div>

          <div className="bg-white rounded-lg shadow p-6">
            <div className="text-gray-500 text-sm">Заказов</div>
            <div className="text-3xl font-bold text-purple-600">
              {stats?.total_orders || 0}
            </div>
          </div>

          <div className="bg-white rounded-lg shadow p-6">
            <div className="text-gray-500 text-sm">Задач</div>
            <div className="text-3xl font-bold text-orange-600">
              {stats?.total_tasks || 0}
            </div>
          </div>
        </div>

        {/* Сумма заказов */}
        <div className="mt-6 bg-white rounded-lg shadow p-6">
          <div className="text-gray-500 text-sm">Общая сумма заказов</div>
          <div className="text-4xl font-bold text-green-600">
            ₽ {stats?.total_amount?.toLocaleString() || 0}
          </div>
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
