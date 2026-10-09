function IncidentTimeline({ events }) {
  return (
    <div className="incident-timeline">
      {events.map((event, index) => (
        <div className="timeline-item" key={index}>
          <div className="timeline-time">
            {event.time}
          </div>

          <div className="timeline-content">
            <strong>{event.title}</strong>
            <p>{event.description}</p>
          </div>
        </div>
      ))}
    </div>
  );
}

export default IncidentTimeline;
