import "./App.css";
import Header from "./components/Header";
import IncidentCard from "./components/IncidentCard";
import IncidentMap from "./components/IncidentMap";

const incident = {
  id: "INC-001",
  type: "Flood",
  urgency: "HIGH",
  peopleAffected: 10,
  resourceNeeded: "Rescue",
  status: "Rescue in Progress",
  updated: "2 min ago",
};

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

          <IncidentCard incident={incident} />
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