import IncidentCard from "./IncidentCard";

function IncidentList({ incidents, onSelect }) {
  return (
    <div className="incident-list">
      {incidents.map((incident) => (
        <IncidentCard
          key={incident.id}
          incident={incident}
          onSelect={onSelect}
        />
      ))}
    </div>
  );
}

export default IncidentList;