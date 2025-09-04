// components/SummaryMetrics.js
export default function SummaryMetrics({ metrics }) {
  const formatCurrency = (amount) => {
    return new Intl.NumberFormat('en-US', {
      style: 'currency',
      currency: 'USD'
    }).format(amount);
  };

  const metricCards = [
    {
      title: 'Total Invoices',
      value: metrics.totalInvoices,
      icon: 'fas fa-file-invoice',
      color: 'bg-blue-500'
    },
    {
      title: 'Total Revenue',
      value: formatCurrency(metrics.totalRevenue),
      icon: 'fas fa-dollar-sign',
      color: 'bg-green-500'
    },
    {
      title: 'Paid Invoices',
      value: metrics.paidInvoices,
      icon: 'fas fa-check-circle',
      color: 'bg-teal-500'
    },
    {
      title: 'Unpaid Invoices',
      value: metrics.unpaidInvoices,
      icon: 'fas fa-exclamation-circle',
      color: 'bg-red-500'
    }
  ];

  return (
    <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-4">
      {metricCards.map((card, index) => (
        <div key={index} className="bg-white overflow-hidden shadow rounded-lg">
          <div className="p-5">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <div className={`${card.color} rounded-md p-3`}>
                  <i className={`${card.icon} text-white text-xl`}></i>
                </div>
              </div>
              <div className="ml-5 w-0 flex-1">
                <dl>
                  <dt className="text-sm font-medium text-gray-500 truncate">
                    {card.title}
                  </dt>
                  <dd className="text-lg font-medium text-gray-900">
                    {card.value}
                  </dd>
                </dl>
              </div>
            </div>
          </div>
        </div>
      ))}
    </div>
  );
}