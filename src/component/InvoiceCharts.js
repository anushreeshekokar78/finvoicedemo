// components/InvoiceCharts.js
import { useState } from 'react';
import { Doughnut, Bar } from 'react-chartjs-2';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  ArcElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  ArcElement,
  Title,
  Tooltip,
  Legend
);

export default function InvoiceCharts({ invoices }) {
  const [activeChart, setActiveChart] = useState('status');

  const statusData = {
    labels: ['Paid', 'Unpaid', 'Overdue'],
    datasets: [
      {
        data: [
          invoices.filter(inv => inv.status === 'paid').length,
          invoices.filter(inv => inv.status === 'unpaid').length,
          invoices.filter(inv => inv.status === 'overdue').length,
        ],
        backgroundColor: [
          'rgb(34, 197, 94)',
          'rgb(249, 115, 22)',
          'rgb(239, 68, 68)'
        ],
        hoverOffset: 4
      }
    ]
  };

  // Get top 5 clients by invoice amount
  const clientRevenue = invoices.reduce((acc, invoice) => {
    if (!acc[invoice.client]) {
      acc[invoice.client] = 0;
    }
    acc[invoice.client] += invoice.amount;
    return acc;
  }, {});

  const sortedClients = Object.entries(clientRevenue)
    .sort((a, b) => b[1] - a[1])
    .slice(0, 5);

  const clientData = {
    labels: sortedClients.map(([client]) => client),
    datasets: [
      {
        label: 'Revenue by Client',
        data: sortedClients.map(([_, amount]) => amount),
        backgroundColor: 'rgb(59, 130, 246)',
      }
    ]
  };

  return (
    <div className="bg-white shadow rounded-lg p-6 mb-6">
      <div className="flex justify-between items-center mb-6">
        <h2 className="text-lg font-medium text-gray-900">Invoice Analytics</h2>
        <div className="flex rounded-md shadow-sm">
          <button
            type="button"
            className={`px-4 py-2 text-sm font-medium rounded-l-md ${
              activeChart === 'status' 
                ? 'bg-blue-600 text-white' 
                : 'bg-white text-gray-700 hover:bg-gray-50'
            }`}
            onClick={() => setActiveChart('status')}
          >
            Status
          </button>
          <button
            type="button"
            className={`px-4 py-2 text-sm font-medium rounded-r-md ${
              activeChart === 'clients' 
                ? 'bg-blue-600 text-white' 
                : 'bg-white text-gray-700 hover:bg-gray-50'
            }`}
            onClick={() => setActiveChart('clients')}
          >
            Top Clients
          </button>
        </div>
      </div>
      
      <div className="h-80">
        {activeChart === 'status' ? (
          <Doughnut 
            data={statusData} 
            options={{ 
              maintainAspectRatio: false,
              plugins: {
                legend: {
                  position: 'bottom'
                }
              }
            }} 
          />
        ) : (
          <Bar 
            data={clientData} 
            options={{ 
              maintainAspectRatio: false,
              plugins: {
                legend: {
                  display: false
                }
              },
              scales: {
                y: {
                  beginAtZero: true,
                  ticks: {
                    callback: function(value) {
                      return '$' + value;
                    }
                  }
                }
              }
            }} 
          />
        )}
      </div>
    </div>
  );
}