

import {
  Activity,
  ArrowDown,
  BrainCircuit,
  Radio,
  Users,
  AlertTriangle,
  ChartNoAxesColumnIncreasing,
  Check,
} from "lucide-react";

function Header() {
  const metrics = [
    {
      value: "12",
      label: "TOTAL SIGNALS",
      note: "↑ 3 new",
      icon: AlertTriangle,
      kind: "red",
    },
    {
      value: "3",
      label: "ESCALATED",
      note: "↑ 1 in last hour",
      icon: ChartNoAxesColumnIncreasing,
      kind: "amber",
    },
    {
      value: "28",
      label: "PEOPLE AFFECTED",
      note: "Across 4 locations",
      icon: Users,
      kind: "blue",
    },
    {
      value: "8",
      label: "ACTIVE RESPONSE",
      note: "Teams deployed",
      icon: Check,
      kind: "green",
    },
  ];

  return (
    <header className="resqlens-hero" id="top">
      <nav className="resqlens-nav">
        <a className="resqlens-brand" href="#top">
          <span className="resqlens-logo">R</span>
          <span>RESQLENS</span>
        </a>

        <div className="resqlens-nav-links">
          <a className="nav-active" href="#top">OVERVIEW</a>
          <a href="#incident-workspace">INCIDENTS</a>
          <a href="#intelligence">INTELLIGENCE</a>
          <a href="#incident-workspace">EVIDENCE</a>
          <a href="#incident-workspace">RESOURCES</a>
        </div>

        <div className="resqlens-live">
          <span />
          LIVE SYSTEM
        </div>
      </nav>

      <section className="resqlens-hero-main">
        <div className="resqlens-hero-copy">
          <div className="resqlens-eyebrow">
            AI-POWERED EMERGENCY RESPONSE ASSISTANT
          </div>

          <h1>
            LIVING INCIDENT
            <br />
            <span>INTELLIGENCE</span>
          </h1>

          <p className="resqlens-description">
            Detects, tracks and analyzes real-time incidents
            from multiple sources to help responders take
            faster, smarter action.
          </p>

          <div className="resqlens-benefits">
            <div>
              <Radio />
              <span>Real-time<br />Monitoring</span>
            </div>
            <div>
              <BrainCircuit />
              <span>AI-powered<br />Analysis</span>
            </div>
            <div>
              <Activity />
              <span>Faster<br />Response</span>
            </div>
            <div>
              <Users />
              <span>Safer<br />Communities</span>
            </div>
          </div>

          <a className="resqlens-explore" href="#incident-workspace">
            <ArrowDown size={17} />
            EXPLORE INCIDENTS
          </a>
        </div>

        <div className="resqlens-scene">
          <div className="scene-grid" aria-hidden="true" />

          <div className="scene-heading">
            <span className="scene-live-dot" />
            LIVE INCIDENTS
          </div>

          <div className="scene-report report-one">
            <span className="report-dot red" />
            <div>
              <strong>Flood risk detected</strong>
              <small>Riverside, AP</small>
              <small>2 min ago</small>
            </div>
          </div>

          <div className="scene-report report-two">
            <span className="report-dot amber" />
            <div>
              <strong>Fire reported</strong>
              <small>Industrial Area</small>
              <small>6 min ago</small>
            </div>
          </div>

          <div className="scene-report report-three">
            <span className="report-dot blue" />
            <div>
              <strong>Medical emergency</strong>
              <small>City Center</small>
              <small>10 min ago</small>
            </div>
          </div>

          <div className="scene-radar radar-one" aria-hidden="true">
            <span />
          </div>
          <div className="scene-radar radar-two" aria-hidden="true">
            <span />
          </div>

          <div className="scene-thumbnails">
            <div className="scene-thumb flood-thumb">
              <strong>Flood</strong>
              <small>Riverside, AP</small>
            </div>

            <div className="scene-thumb fire-thumb">
              <strong>Fire</strong>
              <small>Industrial Area</small>
            </div>

            <div className="scene-thumb medical-thumb">
              <strong>Medical</strong>
              <small>City Center</small>
            </div>
          </div>
        </div>
      </section>

      <section className="resqlens-metrics" id="intelligence">
        {metrics.map((metric) => {
          const Icon = metric.icon;

          return (
            <article className="resqlens-metric" key={metric.label}>
              <div className={`metric-symbol ${metric.kind}`}>
                <Icon size={25} strokeWidth={2.5} />
              </div>

              <div className="metric-copy">
                <strong>{metric.value}</strong>
                <span>{metric.label}</span>
                <small>{metric.note}</small>
              </div>
            </article>
          );
        })}

        <article className="resqlens-monitor-card">
          <Activity size={29} />
          <div>
            <strong>LIVE</strong>
            <span>REAL-TIME DATA MONITORING</span>
          </div>
        </article>
      </section>

      <div className="resqlens-scroll-cue">
        <ArrowDown size={19} />
        <span>SCROLL TO<br />EXPLORE</span>
      </div>
    </header>
  );
}

export default Header;
