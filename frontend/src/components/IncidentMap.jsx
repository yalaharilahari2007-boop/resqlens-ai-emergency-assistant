import {
  MapContainer,
  TileLayer,
  CircleMarker,
  Popup,
} from "react-leaflet";

import "leaflet/dist/leaflet.css";

const incidents = [
  {
    id: "INC-001",
    type: "Flood",
    peopleAffected: 10,
    latitude: 12.9716,
    longitude: 77.5946,
    urgency: "HIGH",
  },
  {
    id: "INC-002",
    type: "Fire",
    peopleAffected: 18,
    latitude: 12.9784,
    longitude: 77.606,
    urgency: "HIGH",
  },
  {
    id: "INC-003",
    type: "Medical Emergency",
    peopleAffected: 4,
    latitude: 12.965,
    longitude: 77.58,
    urgency: "MEDIUM",
  },
];

function getUrgencyStyle(urgency) {
  if (urgency === "HIGH") {
    return {
      color: "#b3261e",
      fillColor: "#b3261e",
      radius: 14,
    };
  }

  if (urgency === "MEDIUM") {
    return {
      color: "#d98b00",
      fillColor: "#d98b00",
      radius: 11,
    };
  }

  return {
    color: "#20a464",
    fillColor: "#20a464",
    radius: 8,
  };
}

function IncidentMap() {
  return (
    <div className="map">
      <MapContainer
        center={[12.9716, 77.5946]}
        zoom={13}
        scrollWheelZoom={true}
        style={{
          height: "100%",
          width: "100%",
          borderRadius: "10px",
        }}
      >
        <TileLayer
          attribution="&copy; OpenStreetMap contributors"
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        />

        {incidents.map((incident) => {
          const urgencyStyle = getUrgencyStyle(
            incident.urgency
          );

          return (
            <CircleMarker
              key={incident.id}
              center={[
                incident.latitude,
                incident.longitude,
              ]}
              radius={urgencyStyle.radius}
              pathOptions={{
                color: urgencyStyle.color,
                fillColor: urgencyStyle.fillColor,
                fillOpacity: 0.85,
                weight: 2,
              }}
            >
              <Popup>
                <strong>{incident.type}</strong>
                <br />
                Incident: {incident.id}
                <br />
                People affected: {incident.peopleAffected}
                <br />
                Urgency: {incident.urgency}
              </Popup>
            </CircleMarker>
          );
        })}
      </MapContainer>
      <div className="map-legend">
  <strong>Incident Severity</strong>

  <div>
    <span className="legend-dot high"></span>
    HIGH
  </div>

  <div>
    <span className="legend-dot medium"></span>
    MEDIUM
  </div>

  <div>
    <span className="legend-dot low"></span>
    LOW
  </div>
</div>
    </div>
  );
}

export default IncidentMap;