
import { useEffect, useState } from "react";
import "./App.css";

import Header from "./components/Header";
import IncidentMap from "./components/IncidentMap";
import IncidentList from "./components/IncidentList";
import FilterBar from "./components/FilterBar";
import IncidentDetails from "./components/IncidentDetails";
import HourlyPulse from "./components/HourlyPulse";
import RiskIndicator from "./components/RiskIndicator";
import { getIncidents, getSignals } from "./services/api";

function normalizeIncident(item) {
  return {
    ...item,
    id: String(item.id),
    type: item.type || item.incident_type || item.category || "Emergency",
    urgency: String(item.urgency || item.severity || "MEDIUM").toUpperCase(),
    severity: String(item.severity || item.urgency || "MEDIUM").toUpperCase(),
    location:
      item.location ||
      item.location_text ||
      item.address ||
      "Location unavailable",
    latitude: item.latitude ?? null,
    longitude: item.longitude ?? null,
    peopleAffected: item.peopleAffected ?? item.people_affected ?? item.people_count ?? 0,
    resourceNeeded: item.resourceNeeded || item.resource_needed || item.resource_required || "Not specified",
    status: item.status || "Active",
    updated: item.updated_at || item.updated || item.created_at || "Recently",
    vulnerability: item.vulnerability || "Not specified",
    confidence: item.confidence ?? null,
    evidence: item.evidence || item.description || item.title || "",
    mergeReason: item.mergeReason || item.merge_reason || "",
    timeline: item.timeline || [],
  };
}

function App() {
  const [incidents, setIncidents] = useState([]);
  const [signals, setSignals] = useState([]);
  const [dataSource, setDataSource] = useState("LOADING");
  const [errorMessage, setErrorMessage] = useState("");
  const [lastUpdated, setLastUpdated] = useState(null);

  const [searchTerm, setSearchTerm] = useState("");
  const [urgencyFilter, setUrgencyFilter] = useState("ALL");
  const [statusFilter, setStatusFilter] = useState("ALL");
  const [typeFilter, setTypeFilter] = useState("ALL");
  const [selectedIncident, setSelectedIncident] = useState(null);

  useEffect(() => {
    let active = true;

    async function loadData() {
      try {
        const [incidentData, signalData] = await Promise.all([
          getIncidents(),
          getSignals(),
        ]);

        if (!active) return;

        setIncidents(
          Array.isArray(incidentData)
            ? incidentData.map(normalizeIncident)
            : []
        );
        setSignals(Array.isArray(signalData) ? signalData : []);
        setDataSource("LIVE");
        setErrorMessage("");
        setLastUpdated(new Date());
      } catch (error) {
        if (!active) return;

        setDataSource("ERROR");
        setErrorMessage(
          "Could not load database data. Check that the backend is running."
        );
        console.error("Failed to load live data:", error);
      }
    }

    loadData();
    const refreshId = setInterval(loadData, 5000);

    return () => {
      active = false;
      clearInterval(refreshId);
    };
  }, []);

  const filteredIncidents = incidents.filter((incident) => {
    const search = searchTerm.toLowerCase();

    const searchableText = [
      incident.id,
      incident.type,
      incident.urgency,
      incident.status,
      incident.location,
      incident.resourceNeeded,
    ]
      .join(" ")
      .toLowerCase();

    return (
      searchableText.includes(search) &&
      (urgencyFilter === "ALL" || incident.urgency === urgencyFilter) &&
      (statusFilter === "ALL" || incident.status === statusFilter) &&
      (typeFilter === "ALL" || incident.type === typeFilter)
    );
  });

  const activeIncidents = incidents.filter(
    (incident) =>
      !["RESOLVED", "CLOSED"].includes(
        String(incident.status).toUpperCase()
      )
  );

  const escalatedIncidents = incidents.filter((incident) =>
    ["HIGH", "CRITICAL", "SEVERE"].includes(incident.urgency)
  );

  const peopleAffected = incidents.reduce(
    (total, incident) => total + (Number(incident.peopleAffected) || 0),
    0
  );

  return (
    <div className="app">
      <Header />

      <div className={`data-source ${dataSource.toLowerCase()}`}>
        <span className="data-source-dot" />
        {dataSource === "LIVE"
          ? "LIVE DATABASE DATA"
          : dataSource === "LOADING"
            ? "CONNECTING TO DATABASE..."
            : "DATABASE CONNECTION ERROR"}
      </div>

      {errorMessage && (
        <p role="alert" className="data-error">
          {errorMessage}
        </p>
      )}

      <section className="live-summary" aria-label="Live database summary">
        <article>
          <span>Total signals</span>
          <strong>{signals.length}</strong>
        </article>
        <article>
          <span>Total incidents</span>
          <strong>{incidents.length}</strong>
        </article>
        <article>
          <span>Active incidents</span>
          <strong>{activeIncidents.length}</strong>
        </article>
        <article>
          <span>High urgency</span>
          <strong>{escalatedIncidents.length}</strong>
        </article>
        <article>
          <span>People affected</span>
          <strong>{peopleAffected}</strong>
        </article>
      </section>

      <p className="last-updated">
        {lastUpdated
          ? `Database refreshed at ${lastUpdated.toLocaleTimeString()} · Auto-refresh every 5 seconds`
          : "Waiting for database response"}
      </p>

      <HourlyPulse />
      <RiskIndicator />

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

      <main className="dashboard" id="incident-workspace">
        <section className="map-section">
          <div className="section-title">
            <h2>Incident Map</h2>
          </div>
          <IncidentMap incidents={filteredIncidents} />
        </section>

        <section className="incident-section">
          <div className="section-title">
            <h2>Incidents from database</h2>
            <span>{filteredIncidents.length} shown</span>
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
    </div>
  );
}

export default App;