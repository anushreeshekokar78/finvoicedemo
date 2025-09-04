// components/QuickActions.js
export default function QuickActions() {
  const actions = [
    {
      title: 'Create Invoice',
      description: 'Create a new invoice for a client',
      icon: 'fas fa-plus',
      color: 'bg-blue-500',
      onClick: () => console.log('Create Invoice clicked')
    },
    {
      title: 'Record Payment',
      description: 'Record a payment received',
      icon: 'fas fa-money-bill-wave',
      color: 'bg-green-500',
      onClick: () => console.log('Record Payment clicked')
    },
    {
      title: 'Send Reminders',
      description: 'Send payment reminders to clients',
      icon: 'fas fa-envelope',
      color: 'bg-yellow-500',
      onClick: () => console.log('Send Reminders clicked')
    },
    {
      title: 'Generate Report',
      description: 'Generate financial reports',
      icon: 'fas fa-chart-bar',
      color: 'bg-purple-500',
      onClick: () => console.log('Generate Report clicked')
    }
  ];

  return (
    <div className="bg-white shadow rounded-lg p-6">
      <h2 className="text-lg font-medium text-gray-900 mb-4">Quick Actions</h2>
      <div className="space-y-4">
        {actions.map((action, index) => (
          <button
            key={index}
            onClick={action.onClick}
            className="w-full flex items-start p-4 rounded-lg border border-gray-200 hover:border-blue-300 hover:bg-blue-50 transition-colors duration-150"
          >
            <div className={`flex-shrink-0 ${action.color} rounded-md p-2`}>
              <i className={`${action.icon} text-white text-lg`}></i>
            </div>
            <div className="ml-4 text-left">
              <p className="text-sm font-medium text-gray-900">{action.title}</p>
              <p className="text-xs text-gray-500">{action.description}</p>
            </div>
          </button>
        ))}
      </div>
    </div>
  );
}