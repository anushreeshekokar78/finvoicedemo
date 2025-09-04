"use client";
import { useState, useEffect } from "react";
import Head from "next/head";

import DashboardHeader from "../component/DashboardHeader";
import SummaryMetrics from "../component/SummaryMetrics";
import InvoiceCharts from "../component/InvoiceCharts";
import QuickActions from "../component/QuickActions";
import AlertsSection from "../component/AlertsSection";
import InvoiceTable from "../component/InvoiceTable";

// 1️⃣ Define a Type for invoices
type Invoice = {
  id: number;
  client: string;
  amount: number;
  status: "paid" | "unpaid" | "overdue";
  dueDate: string;
};

export default function Dashboard() {
  // 2️⃣ Give useState a type
  const [invoices, setInvoices] = useState<Invoice[]>([]);
  const [metrics, setMetrics] = useState({
    totalInvoices: 0,
    totalRevenue: 0,
    paidInvoices: 0,
    unpaidInvoices: 0,
  });

  useEffect(() => {
    // Simulating data fetch
    const fetchData = async () => {
      const invoiceData: Invoice[] = [
        { id: 1, client: "Acme Corp", amount: 2450, status: "paid", dueDate: "2023-06-15" },
        { id: 2, client: "XYZ Ltd", amount: 3850, status: "unpaid", dueDate: "2023-06-22" },
        { id: 3, client: "Tech Solutions", amount: 1250, status: "paid", dueDate: "2023-05-30" },
        { id: 4, client: "Global Services", amount: 5600, status: "unpaid", dueDate: "2023-06-18" },
        { id: 5, client: "Innovate Inc", amount: 3200, status: "paid", dueDate: "2023-06-05" },
        { id: 6, client: "NextGen Tech", amount: 2100, status: "overdue", dueDate: "2023-06-10" },
      ];

      setInvoices(invoiceData);

      // Calculate metrics
      const totalInvoices = invoiceData.length;
      const totalRevenue = invoiceData.reduce((sum, inv) => sum + inv.amount, 0);
      const paidInvoices = invoiceData.filter((inv) => inv.status === "paid").length;
      const unpaidInvoices = invoiceData.filter((inv) => inv.status !== "paid").length;

      setMetrics({
        totalInvoices,
        totalRevenue,
        paidInvoices,
        unpaidInvoices,
      });
    };

    fetchData();
  }, []);

  return (
    <div className="min-h-screen bg-gray-100">
      <Head>
        <title>Finance Dashboard</title>
        <meta name="description" content="Invoice management dashboard" />
        <link rel="icon" href="/favicon.ico" />
      </Head>

      <DashboardHeader />

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <SummaryMetrics metrics={metrics} />

        <div className="mt-8 grid grid-cols-1 gap-5 lg:grid-cols-3">
          <div className="lg:col-span-2">
            <InvoiceCharts invoices={invoices} />
            <InvoiceTable invoices={invoices} />
          </div>

          <div className="space-y-5">
            <QuickActions />
            <AlertsSection invoices={invoices} />
          </div>
        </div>
      </main>
    </div>
  );
}
