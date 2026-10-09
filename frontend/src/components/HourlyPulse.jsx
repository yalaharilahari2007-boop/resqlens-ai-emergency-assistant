function HourlyPulse() {
  const metrics = [
    {
      value: "12",
      label: "New signals",
    },
    {
      value: "3",
      label: "Incidents escalated",
    },
    {
      value: "1",
      label: "High-priority new",
    },
    {
      value: "28",
      label: "People affected",
    },
    {
      value: "2",
      label: "Rescues active",
    },
  ];

  return (
    <section className="hourly-pulse">
      <div className="pulse-header">
        <div>
          <h2>Hourly Pulse</h2>
          <p>What changed in the latest hour</p>
        </div>

        <span className="pulse-time">
          Latest hour
        </span>
      </div>

      <div className="pulse-grid">
        {metrics.map((metric) => (
          <div
            className="pulse-metric"
            key={metric.label}
          >
            <strong>{metric.value}</strong>
            <span>{metric.label}</span>
          </div>
        ))}
      </div>
    </section>
  );
}

export default HourlyPulse;