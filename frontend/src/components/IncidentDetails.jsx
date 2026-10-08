function IncidentDetails({ incident, onClose }) {
  if (!incident) {
    return null;
  }

  return (
    <div className="incident-details">
      <div className="details-header">
        <div>
          <span className="incident-id">
            {incident.id}
          </span>

          <h2>{incident.type}</h2>
        </div>

        <button
          className="close-button"
          onClick={onClose}
        >
          ×
        </button>
      </div>

      <p>
        <strong>Urgency:</strong> {incident.urgency}
      </p>

      <p>
        <strong>People affected:</strong>{" "}
        {incident.peopleAffected}
      </p>

      <p>
        <strong>Resource:</strong>{" "}
        {incident.resourceNeeded}
      </p>

      <p>
        <strong>Status:</strong> {incident.status}
      </p>

      <p>
        <strong>Last updated:</strong>{" "}
        {incident.updated}
      </p>
    </div>
  );
}

export default IncidentDetails;