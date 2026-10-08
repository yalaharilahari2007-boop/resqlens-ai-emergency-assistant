import "./App.css";
import Header from "./components/Header";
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
      {/* Header */}
      <Header />

      {/* Dashboard */}
      <main className="dashboard">

        {/* Map */}
        <section className="map-section">
          <div className="section-title">
            <h2>Incident Map</h2>
          </div>

          <IncidentMap />
        </section>

        {/* Incident Card */}
        <section className="incident-section">
          <div className="section-title">
            <h2>Active Incidents</h2>
            <span>12 Active</span>
          </div>

          <div className="incident-card">

            <div className="card-top">
              <div>
                <span className="incident-id">
                  {incident.id}
                </span>

                <h3>{incident.type}</h3>
              </div>

              <span className="urgency">
                {incident.urgency}
              </span>
            </div>

            <div className="incident-info">

              <div>
                <strong>
                  {incident.peopleAffected}
                </strong>

                <span>
                  People affected
                </span>
              </div>

              <div>
                <strong>
                  {incident.resourceNeeded}
                </strong>

                <span>
                  Resource needed
                </span>
              </div>

            </div>

            <div className="status">
              <span className="status-dot"></span>
              {incident.status}
            </div>

            <div className="updated">
              Updated {incident.updated}
            </div>

          </div>
        </section>

      </main>

      {/* Search and Filters */}
      <div className="filters">

        <input
          type="text"
          placeholder="Search incidents..."
        />

        <button>
          Urgency ▾
        </button>

        <button>
          Status ▾
        </button>

        <button>
          Type ▾
        </button>

      </div>

    </div>
  );
}

export default App;