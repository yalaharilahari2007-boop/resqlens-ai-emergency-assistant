import {
  MapContainer,
  TileLayer,
  CircleMarker,
  Popup,
} from "react-leaflet";

import "leaflet/dist/leaflet.css";

function IncidentMap() {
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

  return (
    <div className="map">
      <MapContainer
        center={[12.9716, 77.5946]}
        zoom={13}
        style={{ height: "100%", width: "100%" }}
      >
        <TileLayer
          attribution="&copy; OpenStreetMap contributors"
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        />

        {incidents.map((incident) => (
          <CircleMarker
            key={incident.id}
            center={[
              incident.latitude,
              incident.longitude,
            ]}
            radius={10}
            pathOptions={{
              fillOpacity: 0.9,
              weight: 2,
            }}
          >
            <Popup>
              <strong>{incident.type}</strong>
              <br />
              {incident.id}
              <br />
              People affected: {incident.peopleAffected}
              <br />
              Urgency: {incident.urgency}
            </Popup>
          </CircleMarker>
        ))}
      </MapContainer>

      <div className="map-label">
        INCIDENT LOCATIONS
      </div>
    </div>
  );
}

export default IncidentMap;