function RiskIndicator() {
  const warnings = [
    {
      level: "HIGH",
      title: "Rising impact",
      description:
        "People affected by the flood incident are increasing.",
    },
    {
      level: "HIGH",
      title: "Active escalation",
      description:
        "The fire incident remains a high-priority response.",
    },
    {
      level: "MEDIUM",
      title: "Watch closely",
      description:
        "Medical assistance requests are increasing in the area.",
    },
  ];

  return (
    <section className="risk-indicator">
      <div className="risk-header">
        <div>
          <h2>Early Warning</h2>
          <p>Changes that may require attention</p>
        </div>
      </div>

      <div className="risk-list">
        {warnings.map((warning, index) => (
          <div
            className="risk-item"
            key={index}
          >
            <div className="risk-level">
              {warning.level}
            </div>

            <div className="risk-content">
              <strong>{warning.title}</strong>
              <p>{warning.description}</p>
            </div>
          </div>
        ))}
      </div>
    </section>
  );
}

export default RiskIndicator;