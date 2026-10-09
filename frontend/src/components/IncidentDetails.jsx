import IncidentTimeline from "./IncidentTimeline";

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
          <p className="details-location">
            {incident.location}
          </p>
        </div>

        <button
          className="close-button"
          onClick={onClose}
        >
          ×
        </button>
      </div>

      <div className="details-grid">
        <div>
          <strong>{incident.urgency}</strong>
          <span>Urgency</span>
        </div>

        <div>
          <strong>{incident.severity}</strong>
          <span>Severity</span>
        </div>

        <div>
          <strong>{incident.peopleAffected}</strong>
          <span>People affected</span>
        </div>

        <div>
          <strong>{incident.confidence}%</strong>
          <span>Confidence</span>
        </div>
      </div>

      <div className="details-response">
        <div className="details-section">
          <h3>Vulnerability</h3>
          <p>{incident.vulnerability}</p>
        </div>

        <div className="details-section">
          <h3>Primary Resource</h3>
          <p>{incident.resourceNeeded}</p>
        </div>

        <div className="details-section">
          <h3>Current Status</h3>
          <p>{incident.status}</p>
        </div>
      </div>

      <div className="details-section">
        <h3>Evidence</h3>
        <p>{incident.evidence}</p>
      </div>

      <div className="details-section">
        <h3>Why merged?</h3>
        <p>{incident.mergeReason}</p>
      </div>

      {incident.timeline && (
        <div className="details-section">
          <h3>Incident Timeline</h3>

          <IncidentTimeline
            events={incident.timeline}
          />
        </div>
      )}

      <div className="details-section">
        <h3>Last Updated</h3>
        <p>{incident.updated}</p>
      </div>
    </div>
  );
}

export default IncidentDetails;