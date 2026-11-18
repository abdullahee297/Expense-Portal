
import { useState } from "react";
import { useAuth } from "../../context/AuthContext";

const navigation = [
  { name: "Dashboard", icon: "▦", active: true },
  { name: "Employees", icon: "♙" },
  { name: "Expense Claims", icon: "▤" },
  { name: "Payments", icon: "₹" },
  { name: "Reports", icon: "▥" },
];

const stats = [
  {
    title: "Total Employees",
    value: "0",
    subtitle: "Registered employees",
    icon: "♙",
    color: "bg-blue-50 text-blue-600",
  },
  {
    title: "Pending Expenses",
    value: "0",
    subtitle: "Awaiting approval",
    icon: "◷",
    color: "bg-amber-50 text-amber-600",
  },
  {
    title: "Approved Expenses",
    value: "0",
    subtitle: "Approved claims",
    icon: "✓",
    color: "bg-emerald-50 text-emerald-600",
  },
  {
    title: "Total Payments",
    value: "PKR 0",
    subtitle: "Total amount paid",
    icon: "₹",
    color: "bg-purple-50 text-purple-600",
  },
];

export default function AdminDashboard() {
  const { user, logout } = useAuth();
  const [sidebarOpen, setSidebarOpen] = useState(false);

  return (
    <div className="min-h-screen bg-slate-50">

      {/* Mobile overlay */}
      {sidebarOpen && (
        <div
          className="fixed inset-0 z-40 bg-black/40 lg:hidden"
          onClick={() => setSidebarOpen(false)}
        />
      )}

      {/* Sidebar */}
      <aside
        className={`fixed inset-y-0 left-0 z-50 flex w-64 flex-col
        bg-slate-950 text-white transition-transform duration-300
        lg:translate-x-0 ${
          sidebarOpen ? "translate-x-0" : "-translate-x-full"
        }`}
      >
        <div className="flex h-20 items-center gap-3 border-b border-slate-800 px-6">
          <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-blue-600 text-xl font-bold">
            E
          </div>

          <div>
            <h1 className="text-lg font-bold">Expense Portal</h1>
            <p className="text-xs text-slate-400">Management System</p>
          </div>
        </div>

        <div className="px-4 py-7">
          <p className="mb-4 px-3 text-xs font-semibold uppercase tracking-widest text-slate-500">
            Main Menu
          </p>

          <nav className="space-y-2">
            {navigation.map((item) => (
              <button
                key={item.name}
                type="button"
                disabled={!item.active}
                onClick={() => setSidebarOpen(false)}
                className={`flex w-full items-center gap-3 rounded-xl px-4 py-3 text-sm font-medium transition ${
                  item.active
                    ? "bg-blue-600 text-white shadow-lg shadow-blue-950/30"
                    : "cursor-not-allowed text-slate-400"
                }`}
              >
                <span className="w-5 text-center text-lg">
                  {item.icon}
                </span>
                {item.name}
                {!item.active && (
                  <span className="ml-auto text-[10px] text-slate-600">
                    SOON
                  </span>
                )}
              </button>
            ))}
          </nav>
        </div>

        <div className="mt-auto border-t border-slate-800 p-5">
          <div className="flex items-center gap-3">
            <div className="flex h-10 w-10 items-center justify-center rounded-full bg-slate-700 font-semibold">
              {user?.full_name?.charAt(0)?.toUpperCase() || "A"}
            </div>

            <div className="min-w-0 flex-1">
              <p className="truncate text-sm font-semibold">
                {user?.full_name || "Administrator"}
              </p>
              <p className="text-xs text-slate-400">Administrator</p>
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

      {/* Main content */}
      <div className="min-h-screen lg:ml-64">

        {/* Header */}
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
                Dashboard
              </h2>
              <p className="hidden text-xs text-slate-500 sm:block">
                Expense management overview
              </p>
            </div>
          </div>

          <div className="flex items-center gap-3">
            <div className="hidden text-right sm:block">
              <p className="text-sm font-semibold text-slate-800">
                {user?.full_name}
              </p>
              <p className="text-xs text-slate-500">
                {user?.role}
              </p>
            </div>

            <div className="flex h-10 w-10 items-center justify-center rounded-full bg-blue-100 font-bold text-blue-700">
              {user?.full_name?.charAt(0)?.toUpperCase() || "A"}
            </div>
          </div>
        </header>

        <main className="mx-auto max-w-7xl p-5 sm:p-8">

          {/* Welcome */}
          <section className="mb-8 flex flex-col justify-between gap-4 sm:flex-row sm:items-center">
            <div>
              <h1 className="text-2xl font-bold text-slate-900 sm:text-3xl">
                Welcome back, {user?.full_name || "Admin"}
              </h1>

              <p className="mt-2 text-sm text-slate-500">
                Here's what's happening with your expense portal.
              </p>
            </div>

            <div className="rounded-xl border border-slate-200 bg-white px-4 py-3 text-sm text-slate-600">
              <span className="mr-2 text-emerald-500">●</span>
              System Overview
            </div>
          </section>

          {/* Statistics */}
          <section>
            <div className="mb-4">
              <h3 className="font-bold text-slate-900">
                Overview Statistics
              </h3>
              <p className="mt-1 text-sm text-slate-500">
                Summary of portal activities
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

          {/* Lower dashboard */}
          <section className="mt-8 grid grid-cols-1 gap-6 xl:grid-cols-3">

            {/* Recent activity */}
            <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm xl:col-span-2">
              <div className="flex items-center justify-between">
                <div>
                  <h3 className="font-bold text-slate-900">
                    Recent Expense Claims
                  </h3>
                  <p className="mt-1 text-sm text-slate-500">
                    Latest employee submissions
                  </p>
                </div>

                <span className="rounded-lg bg-blue-50 px-3 py-2 text-xs font-semibold text-blue-600">
                  All Claims
                </span>
              </div>

              <div className="mt-8 overflow-x-auto">
                <table className="w-full text-left text-sm">
                  <thead>
                    <tr className="border-b border-slate-100 text-xs uppercase text-slate-400">
                      <th className="pb-4 font-semibold">Expense</th>
                      <th className="pb-4 font-semibold">Employee</th>
                      <th className="pb-4 font-semibold">Amount</th>
                      <th className="pb-4 font-semibold">Status</th>
                    </tr>
                  </thead>

                  <tbody>
                    <tr>
                      <td colSpan="4" className="py-12 text-center">
                        <div className="text-3xl text-slate-300">▤</div>
                        <p className="mt-3 font-medium text-slate-600">
                          No expense claims available
                        </p>
                        <p className="mt-1 text-xs text-slate-400">
                          Submitted expense claims will appear here.
                        </p>
                      </td>
                    </tr>
                  </tbody>
                </table>
              </div>
            </div>

            {/* Quick information */}
            <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
              <h3 className="font-bold text-slate-900">
                Expense Management
              </h3>

              <p className="mt-1 text-sm text-slate-500">
                Current portal workflow
              </p>

              <div className="mt-6 space-y-5">
                {[
                  ["1", "Employee Submission", "Employees submit expense claims."],
                  ["2", "Admin Approval", "Admin reviews and approves or rejects claims."],
                  ["3", "Payment Processing", "Admin records the full expense payment."],
                ].map(([number, title, description]) => (
                  <div key={number} className="flex gap-3">
                    <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-lg bg-blue-50 font-bold text-blue-600">
                      {number}
                    </div>

                    <div>
                      <h4 className="text-sm font-semibold text-slate-800">
                        {title}
                      </h4>
                      <p className="mt-1 text-xs leading-5 text-slate-500">
                        {description}
                      </p>
                    </div>
                  </div>
                ))}
              </div>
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
