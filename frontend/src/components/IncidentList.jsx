import IncidentCard from "./IncidentCard";

function IncidentList({ incidents }) {
  return (
    <div className="incident-list">
      {incidents.map((incident) => (
        <IncidentCard
          key={incident.id}
          incident={incident}
        />
      ))}
    </div>
  );
}

export default IncidentList;