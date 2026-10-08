import "./App.css";
import Header from "./components/Header";
import IncidentMap from "./components/IncidentMap";
import IncidentList from "./components/IncidentList";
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
            <span>12 Active</span>
          </div>
          <IncidentList incidents={incidents} />
        </section>

      </main>

      <div className="filters">
        <input
          type="text"
          placeholder="Search incidents..."
        />

        <button>Urgency ▾</button>
        <button>Status ▾</button>
        <button>Type ▾</button>
      </div>
    </div>
  );
}

export default App;