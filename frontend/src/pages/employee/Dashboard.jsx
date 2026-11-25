
import { useState } from "react";
import { useAuth } from "../../context/AuthContext";

const stats = [
  {
    title: "Total Claims",
    value: "0",
    subtitle: "All submitted expenses",
    icon: "▤",
    color: "bg-blue-50 text-blue-600",
  },
  {
    title: "Pending Claims",
    value: "0",
    subtitle: "Awaiting admin review",
    icon: "◷",
    color: "bg-amber-50 text-amber-600",
  },
  {
    title: "Approved Claims",
    value: "0",
    subtitle: "Approved expenses",
    icon: "✓",
    color: "bg-emerald-50 text-emerald-600",
  },
  {
    title: "Total Paid",
    value: "PKR 0",
    subtitle: "Payments received",
    icon: "Rs",
    color: "bg-purple-50 text-purple-600",
  },
];

export default function EmployeeDashboard() {
  const { user, logout } = useAuth();
  const [sidebarOpen, setSidebarOpen] = useState(false);

  return (
    <div className="min-h-screen bg-slate-50">

      {sidebarOpen && (
        <div
          className="fixed inset-0 z-40 bg-black/40 lg:hidden"
          onClick={() => setSidebarOpen(false)}
        />
      )}

      {/* Sidebar */}
      <aside
        className={`fixed inset-y-0 left-0 z-50 flex w-64 flex-col bg-slate-950 text-white transition-transform duration-300 lg:translate-x-0 ${
          sidebarOpen ? "translate-x-0" : "-translate-x-full"
        }`}
      >
        <div className="flex h-20 items-center gap-3 border-b border-slate-800 px-6">
          <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-blue-600 text-xl font-bold">
            E
          </div>

          <div>
            <h1 className="text-lg font-bold">Expense Portal</h1>
            <p className="text-xs text-slate-400">Employee Workspace</p>
          </div>
        </div>

        <div className="px-4 py-7">
          <p className="mb-4 px-3 text-xs font-semibold uppercase tracking-widest text-slate-500">
            Main Menu
          </p>

          <nav className="space-y-2">
            <button className="flex w-full items-center gap-3 rounded-xl bg-blue-600 px-4 py-3 text-sm font-medium text-white">
              <span className="text-lg">▦</span>
              Dashboard
            </button>

            <button
              disabled
              className="flex w-full cursor-not-allowed items-center gap-3 rounded-xl px-4 py-3 text-sm text-slate-400"
            >
              <span className="text-lg">＋</span>
              Submit Expense
              <span className="ml-auto text-[10px] text-slate-600">SOON</span>
            </button>

            <button
              disabled
              className="flex w-full cursor-not-allowed items-center gap-3 rounded-xl px-4 py-3 text-sm text-slate-400"
            >
              <span className="text-lg">▤</span>
              My Expenses
              <span className="ml-auto text-[10px] text-slate-600">SOON</span>
            </button>

            <button
              disabled
              className="flex w-full cursor-not-allowed items-center gap-3 rounded-xl px-4 py-3 text-sm text-slate-400"
            >
              <span className="text-lg">Rs</span>
              Payment History
              <span className="ml-auto text-[10px] text-slate-600">SOON</span>
            </button>
          </nav>
        </div>

        <div className="mt-auto border-t border-slate-800 p-5">
          <div className="flex items-center gap-3">
            <div className="flex h-10 w-10 items-center justify-center rounded-full bg-slate-700 font-semibold">
              {user?.full_name?.charAt(0)?.toUpperCase() || "E"}
            </div>

            <div className="min-w-0 flex-1">
              <p className="truncate text-sm font-semibold">
                {user?.full_name || "Employee"}
              </p>
              <p className="text-xs text-slate-400">
                {user?.employee_id || "Employee"}
              </p>
            </div>
          </div>

          <button
            onClick={logout}
            className="mt-5 w-full rounded-lg border border-slate-700 px-4 py-2.5 text-sm text-slate-300 transition hover:border-red-500 hover:bg-red-500/10 hover:text-red-400"
          >
            ↪ Sign Out
          </button>
        </div>
      </aside>

      {/* Main Content */}
      <div className="min-h-screen lg:ml-64">

        <header className="sticky top-0 z-30 flex h-20 items-center justify-between border-b border-slate-200 bg-white px-5 sm:px-8">
          <div className="flex items-center gap-3">
            <button
              onClick={() => setSidebarOpen(!sidebarOpen)}
              className="rounded-lg border border-slate-200 p-2 text-slate-700 lg:hidden"
            >
              ☰
            </button>

            <div>
              <h2 className="text-lg font-bold text-slate-900">
                Employee Dashboard
              </h2>
              <p className="hidden text-xs text-slate-500 sm:block">
                Your personal expense workspace
              </p>
            </div>
          </div>

          <div className="flex h-10 w-10 items-center justify-center rounded-full bg-blue-100 font-bold text-blue-700">
            {user?.full_name?.charAt(0)?.toUpperCase() || "E"}
          </div>
        </header>

        <main className="mx-auto max-w-7xl p-5 sm:p-8">

          {/* Welcome */}
          <section className="mb-8">
            <h1 className="text-2xl font-bold text-slate-900 sm:text-3xl">
              Welcome back, {user?.full_name || "Employee"}
            </h1>

            <p className="mt-2 text-sm text-slate-500">
              Manage your expense claims and monitor your payments.
            </p>

            <div className="mt-4 flex flex-wrap gap-3 text-sm">
              <span className="rounded-lg bg-blue-50 px-3 py-2 font-medium text-blue-700">
                ID: {user?.employee_id || "N/A"}
              </span>

              <span className="rounded-lg bg-slate-100 px-3 py-2 text-slate-600">
                Department: {user?.department || "N/A"}
              </span>
            </div>
          </section>

          {/* Statistics */}
          <section>
            <div className="mb-4">
              <h3 className="font-bold text-slate-900">
                Expense Overview
              </h3>
              <p className="mt-1 text-sm text-slate-500">
                Your expense activity summary
              </p>
            </div>

            <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 xl:grid-cols-4">
              {stats.map((stat) => (
                <div
                  key={stat.title}
                  className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm transition hover:-translate-y-1 hover:shadow-md"
                >
                  <div className="flex items-center justify-between">
                    <p className="text-sm font-medium text-slate-500">
                      {stat.title}
                    </p>

                    <div className={`flex h-11 w-11 items-center justify-center rounded-xl text-xl font-bold ${stat.color}`}>
                      {stat.icon}
                    </div>
                  </div>

                  <h3 className="mt-5 text-2xl font-bold text-slate-900">
                    {stat.value}
                  </h3>

                  <p className="mt-1 text-xs text-slate-500">
                    {stat.subtitle}
                  </p>
                </div>
              ))}
            </div>
          </section>

          {/* Recent Expenses */}
          <section className="mt-8 rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
            <div className="flex flex-col justify-between gap-3 sm:flex-row sm:items-center">
              <div>
                <h3 className="font-bold text-slate-900">
                  Recent Expense Claims
                </h3>
                <p className="mt-1 text-sm text-slate-500">
                  Track the status of your submitted expenses.
                </p>
              </div>

              <span className="w-fit rounded-lg bg-blue-50 px-3 py-2 text-xs font-semibold text-blue-600">
                My Submissions
              </span>
            </div>

            <div className="mt-8 overflow-x-auto">
              <table className="w-full text-left text-sm">
                <thead>
                  <tr className="border-b border-slate-100 text-xs uppercase text-slate-400">
                    <th className="pb-4 font-semibold">Expense Title</th>
                    <th className="pb-4 font-semibold">Date</th>
                    <th className="pb-4 font-semibold">Amount</th>
                    <th className="pb-4 font-semibold">Status</th>
                  </tr>
                </thead>

                <tbody>
                  <tr>
                    <td colSpan="4" className="py-12 text-center">
                      <div className="text-3xl text-slate-300">▤</div>

                      <p className="mt-3 font-medium text-slate-600">
                        No expense claims submitted
                      </p>

                      <p className="mt-1 text-xs text-slate-400">
                        Your expense submissions will appear here.
                      </p>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
          </section>

          <footer className="mt-10 border-t border-slate-200 py-5 text-center text-xs text-slate-400">
            Expense Management Portal © {new Date().getFullYear()}
          </footer>

        </main>
      </div>
    </div>
  );
}
