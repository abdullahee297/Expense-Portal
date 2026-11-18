
import { useAuth } from "../../context/AuthContext";

export default function EmployeeDashboard() {
  const { user, logout } = useAuth();

  return (
    <div className="min-h-screen bg-slate-100">
      <header className="bg-slate-900 text-white px-8 py-5 flex justify-between items-center">
        <h1 className="text-xl font-bold">Expense Portal | Employee</h1>

        <button
          onClick={logout}
          className="bg-red-600 hover:bg-red-700 px-4 py-2 rounded-lg"
        >
          Logout
        </button>
      </header>

      <main className="max-w-7xl mx-auto p-8">
        <h2 className="text-2xl font-bold text-slate-900">
          Employee Dashboard
        </h2>

        <p className="text-slate-600 mt-2">
          Welcome, {user?.full_name}
        </p>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-8">
          {[
            ["My Expense Claims", "0"],
            ["Pending Claims", "0"],
            ["Paid Expenses", "PKR 0"],
          ].map(([title, value]) => (
            <div
              key={title}
              className="bg-white p-6 rounded-xl shadow-sm"
            >
              <p className="text-slate-500">{title}</p>
              <h3 className="text-2xl font-bold mt-3">{value}</h3>
            </div>
          ))}
        </div>
      </main>
    </div>
  );
}
