import { useState } from "react";

import "./App.css";

import Header from "./components/Header";
import IncidentMap from "./components/IncidentMap";
import IncidentList from "./components/IncidentList";
import FilterBar from "./components/FilterBar";
import IncidentDetails from "./components/IncidentDetails";

const incidents = [
  {
    id: "INC-001",
    type: "Flood",
    urgency: "HIGH",
    peopleAffected: 10,
    resourceNeeded: "Rescue",
    status: "Rescue in Progress",
    updated: "2 min ago",
  },
  {
    id: "INC-002",
    type: "Fire",
    urgency: "HIGH",
    peopleAffected: 18,
    resourceNeeded: "Fire Rescue",
    status: "Active",
    updated: "5 min ago",
  },
  {
    id: "INC-003",
    type: "Medical Emergency",
    urgency: "MEDIUM",
    peopleAffected: 4,
    resourceNeeded: "Ambulance",
    status: "Active",
    updated: "8 min ago",
  },
];

function App() {
  const [searchTerm, setSearchTerm] = useState("");
  const [urgencyFilter, setUrgencyFilter] = useState("ALL");
  const [statusFilter, setStatusFilter] = useState("ALL");
  const [typeFilter, setTypeFilter] = useState("ALL");
  const [selectedIncident, setSelectedIncident] =
    useState(null);

  const filteredIncidents = incidents.filter((incident) => {
    const search = searchTerm.toLowerCase();

    const matchesSearch =
      incident.id.toLowerCase().includes(search) ||
      incident.type.toLowerCase().includes(search) ||
      incident.urgency.toLowerCase().includes(search) ||
      incident.status.toLowerCase().includes(search) ||
      incident.resourceNeeded.toLowerCase().includes(search);

    const matchesUrgency =
      urgencyFilter === "ALL" ||
      incident.urgency === urgencyFilter;

    const matchesStatus =
      statusFilter === "ALL" ||
      incident.status === statusFilter;

    const matchesType =
      typeFilter === "ALL" ||
      incident.type === typeFilter;

    return (
      matchesSearch &&
      matchesUrgency &&
      matchesStatus &&
      matchesType
    );
  });

  return (
    <div className="app">
      <Header />

      <main className="dashboard">
        <section className="map-section">
          <div className="section-title">
            <h2>Incident Map</h2>
          </div>

          <IncidentMap />
        </section>

        <section className="incident-section">
          <div className="section-title">
            <h2>Active Incidents</h2>
            <span>{filteredIncidents.length} Active</span>
          </div>

          <IncidentList
            incidents={filteredIncidents}
            onSelect={setSelectedIncident}
          />
        </section>
           </main>

      {selectedIncident && (
        <IncidentDetails
          incident={selectedIncident}
          onClose={() => setSelectedIncident(null)}
        />
      )}

      <FilterBar
        searchTerm={searchTerm}
        onSearch={setSearchTerm}
        urgencyFilter={urgencyFilter}
        onUrgencyChange={setUrgencyFilter}
        statusFilter={statusFilter}
        onStatusChange={setStatusFilter}
        typeFilter={typeFilter}
        onTypeChange={setTypeFilter}
      />
    </div>
  );
}

export default App;