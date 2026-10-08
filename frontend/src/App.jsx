import { useEffect, useState } from "react";

import "./App.css";

import Header from "./components/Header";
import IncidentMap from "./components/IncidentMap";
import IncidentList from "./components/IncidentList";
import FilterBar from "./components/FilterBar";
import IncidentDetails from "./components/IncidentDetails";
import HourlyPulse from "./components/HourlyPulse";
import RiskIndicator from "./components/RiskIndicator";
import { getIncidents } from "./services/api";

const mockIncidents = [
  {
    id: "INC-001",
    latitude: 12.9716,
    longitude: 77.5946,
    type: "Flood",
    urgency: "HIGH",
    severity: "HIGH",
    location: "Bengaluru",
    peopleAffected: 10,
    vulnerability: "High-risk residents",
    resourceNeeded: "Rescue",
    status: "Rescue in Progress",
    confidence: 92,
    evidence:
      "Multiple emergency reports from nearby locations",
    mergeReason:
      "Signals were geographically close and described the same flooding event.",
    timeline: [
      {
        time: "09:12",
        title: "Incident detected",
        description: "3 people initially reported affected.",
      },
      {
        time: "09:27",
        title: "People affected increased",
        description: "3 → 8 people affected.",
      },
      {
        time: "09:41",
        title: "Severity increased",
        description: "MEDIUM → HIGH.",
      },
      {
        time: "10:05",
        title: "People affected increased",
        description: "8 → 15 people affected.",
      },
      {
        time: "10:22",
        title: "Rescue started",
        description: "Rescue resources were dispatched.",
      },
    ],
    updated: "2 min ago",
  },
  {
    id: "INC-002",
    latitude: 12.9784,
    longitude: 77.606,
    type: "Fire",
    urgency: "HIGH",
    severity: "HIGH",
    location: "Bengaluru",
    peopleAffected: 18,
    vulnerability: "Residents inside affected building",
    resourceNeeded: "Fire Rescue",
    status: "Active",
    confidence: 88,
    evidence:
      "Emergency call reporting smoke and trapped residents",
    mergeReason:
      "Multiple reports referenced the same building and fire.",
    updated: "5 min ago",
  },
  {
    id: "INC-003",
    latitude: 12.965,
    longitude: 77.58,
    type: "Medical Emergency",
    urgency: "MEDIUM",
    severity: "MEDIUM",
    location: "Bengaluru",
    peopleAffected: 4,
    vulnerability: "Patients requiring urgent care",
    resourceNeeded: "Ambulance",
    status: "Active",
    confidence: 84,
    evidence:
      "Medical assistance requests from the same area",
    mergeReason:
      "Reports were close in location and time.",
    updated: "8 min ago",
  },
];

function App() {
 const [incidents, setIncidents] =
  useState(mockIncidents);

const [dataSource, setDataSource] =
  useState("DEMO");
  const [searchTerm, setSearchTerm] = useState("");
  const [urgencyFilter, setUrgencyFilter] =
    useState("ALL");
  const [statusFilter, setStatusFilter] =
    useState("ALL");
  const [typeFilter, setTypeFilter] =
    useState("ALL");
  const [selectedIncident, setSelectedIncident] =
    useState(null);

  useEffect(() => {
    const useBackend =
      import.meta.env.VITE_USE_BACKEND === "true";

    if (!useBackend) {
      return;
    }

    async function loadIncidents() {
      try {
        const data = await getIncidents();

      if (Array.isArray(data)) {
  setIncidents(data);
  setDataSource("LIVE");
}
      } catch (error) {
        console.warn(
          "Backend unavailable. Using mock incidents.",
          error
        );

       setIncidents(mockIncidents);
setDataSource("DEMO");
      }
    }

    loadIncidents();
  }, []);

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

<div className={`data-source ${dataSource.toLowerCase()}`}>
  <span className="data-source-dot"></span>
  {dataSource === "LIVE"
    ? "LIVE DATA"
    : "DEMO DATA"}
</div>

<HourlyPulse />

      <RiskIndicator />

      <main className="dashboard">
        <section className="map-section">
          <div className="section-title">
            <h2>Incident Map</h2>
          </div>

          <IncidentMap incidents={incidents} />
        </section>

        <section className="incident-section">
          <div className="section-title">
            <h2>Active Incidents</h2>
            <span>
              {filteredIncidents.length} Active
            </span>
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