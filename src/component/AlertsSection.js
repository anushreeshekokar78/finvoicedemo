// components/AlertsSection.js
export default function AlertsSection({ invoices }) {
  // Find overdue invoices (in a real app, would compare with current date)
  const overdueInvoices = invoices.filter(inv => inv.status === 'overdue');
  
  // Find upcoming invoices (in a real app, would compare with current date)
  const upcomingInvoices = invoices.filter(inv => inv.status === 'unpaid').slice(0, 3);

  return (
    <div className="bg-white shadow rounded-lg p-6">
      <h2 className="text-lg font-medium text-gray-900 mb-4">Alerts & Reminders</h2>
      
      {overdueInvoices.length > 0 && (
        <div className="mb-6">
          <h3 className="text-sm font-medium text-red-600 mb-2">Overdue Invoices</h3>
          <ul className="space-y-2">
            {overdueInvoices.map(invoice => (
              <li key={invoice.id} className="flex justify-between p-2 bg-red-50 rounded-md">
                <div>
                  <p className="text-sm font-medium text-gray-900">#{invoice.id} - {invoice.client}</p>
                  <p className="text-xs text-gray-500">Due: {invoice.dueDate}</p>
                </div>
                <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-red-100 text-red-800">
                  ${invoice.amount}
                </span>
              </li>
            ))}
          </ul>
        </div>
      )}
      
      {upcomingInvoices.length > 0 && (
        <div>
          <h3 className="text-sm font-medium text-yellow-600 mb-2">Upcoming Payments</h3>
          <ul className="space-y-2">
            {upcomingInvoices.map(invoice => (
              <li key={invoice.id} className="flex justify-between p-2 bg-yellow-50 rounded-md">
                <div>
                  <p className="text-sm font-medium text-gray-900">#{invoice.id} - {invoice.client}</p>
                  <p className="text-xs text-gray-500">Due: {invoice.dueDate}</p>
                </div>
                <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-yellow-100 text-yellow-800">
                  ${invoice.amount}
                </span>
              </li>
            ))}
          </ul>
        </div>
      )}
      
      {overdueInvoices.length === 0 && upcomingInvoices.length === 0 && (
        <div className="text-center py-4">
          <i className="fas fa-check-circle text-green-500 text-3xl mb-2"></i>
          <p className="text-sm text-gray-500">No alerts at this time</p>
        </div>
      )}
    </div>
  );
}