function IncidentCard({ incident, onSelect }) {
  return (
   <div
  className="incident-card"
  onClick={() => onSelect(incident)}
>
      <div className="card-top">
        <div>
          <span className="incident-id">
            {incident.id}
          </span>

          <h3>{incident.type}</h3>
        </div>

        <span className="urgency">
          {incident.urgency}
        </span>
      </div>

      <div className="incident-info">
        <div>
          <strong>{incident.peopleAffected}</strong>
          <span>People affected</span>
        </div>

        <div>
          <strong>{incident.resourceNeeded}</strong>
          <span>Resource needed</span>
        </div>
      </div>

      <div className="status">
        <span className="status-dot"></span>
        {incident.status}
      </div>

      <div className="updated">
        Updated {incident.updated}
      </div>
    </div>
  );
}

export default IncidentCard;
