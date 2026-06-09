import { useMemo, useState } from 'react';
import {
  Braces,
  CheckCircle2,
  Clipboard,
  Database,
  FileCode2,
  GitBranch,
  Loader2,
  Network,
  Rocket,
  ShieldCheck,
  Sparkles,
} from 'lucide-react';

const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000';

const samplePrompt =
  'Build a SaaS project management platform where teams can create workspaces, invite members, manage tasks on kanban boards, track deadlines, view analytics, and let admins audit user activity.';

const tabs = [
  { id: 'requirements', label: 'Requirements', icon: Clipboard },
  { id: 'uml', label: 'Flow', icon: GitBranch },
  { id: 'schema', label: 'Data', icon: Database },
  { id: 'api', label: 'API', icon: Network },
  { id: 'backend', label: 'Code', icon: FileCode2 },
];

function Pill({ children }) {
  return <span className="pill">{children}</span>;
}

function OutputPanel({ activeTab, result }) {
  if (!result) {
    return (
      <section className="empty-state">
        <Sparkles size={34} />
        <h2>Describe your product and generate the blueprint.</h2>
        <p>The backend will return requirements, system flow, database schema, API routes, and starter service code.</p>
      </section>
    );
  }

  if (activeTab === 'requirements') {
    const req = result.requirements;
    return (
      <section className="output-grid">
        <div className="panel wide">
          <h2>Product Summary</h2>
          <p>{req.summary}</p>
          <div className="pill-row">{req.entities.map((item) => <Pill key={item}>{item}</Pill>)}</div>
        </div>
        <div className="panel">
          <h3>Functional Requirements</h3>
          <ul>{req.functional_requirements.map((item) => <li key={item}>{item}</li>)}</ul>
        </div>
        <div className="panel">
          <h3>Quality Bar</h3>
          <ul>{req.non_functional_requirements.map((item) => <li key={item}>{item}</li>)}</ul>
        </div>
        <div className="panel wide">
          <h3>Risk Notes</h3>
          <ul>{req.risks.map((item) => <li key={item}>{item}</li>)}</ul>
        </div>
      </section>
    );
  }

  const value = result[activeTab];
  return (
    <section className="code-shell">
      <div className="code-topbar">
        <span>{tabs.find((tab) => tab.id === activeTab)?.label} Artifact</span>
        <button type="button" onClick={() => navigator.clipboard.writeText(value)}>
          <Clipboard size={16} />
          Copy
        </button>
      </div>
      <pre><code>{value}</code></pre>
    </section>
  );
}

export default function App() {
  const [requirement, setRequirement] = useState(samplePrompt);
  const [activeTab, setActiveTab] = useState('requirements');
  const [record, setRecord] = useState(null);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const wordCount = useMemo(() => requirement.trim().split(/\s+/).filter(Boolean).length, [requirement]);

  async function generate() {
    setLoading(true);
    setError('');
    try {
      const response = await fetch(`${API_URL}/generate`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ requirement }),
      });
      const data = await response.json();
      if (!response.ok) {
        throw new Error(data.detail?.[0]?.msg || data.detail || 'Generation failed');
      }
      setRecord(data);
      setActiveTab('requirements');
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="app-shell">
      <section className="workspace">
        <aside className="composer">
          <div className="brand">
            <div className="brand-mark"><Braces size={24} /></div>
            <div>
              <h1>Autonomous Software Engineer</h1>
              <p>Requirements to production-ready architecture assets.</p>
            </div>
          </div>

          <div className="status-strip">
            <span><ShieldCheck size={16} /> Validated API</span>
            <span><Rocket size={16} /> Full-stack scaffold</span>
          </div>

          <label htmlFor="requirement">Product Requirement</label>
          <textarea
            id="requirement"
            value={requirement}
            onChange={(event) => setRequirement(event.target.value)}
            placeholder="Describe the app, users, workflows, data, integrations, and constraints..."
          />
          <div className="composer-footer">
            <span>{wordCount} words</span>
            <button type="button" onClick={generate} disabled={loading || requirement.trim().length < 20}>
              {loading ? <Loader2 className="spin" size={18} /> : <Sparkles size={18} />}
              Generate
            </button>
          </div>
          {error && <p className="error">{error}</p>}
        </aside>

        <section className="results">
          <header className="results-header">
            <div>
              <p className="eyebrow">Architecture Workspace</p>
              <h2>{record ? 'Generated software blueprint' : 'Ready for your first generation'}</h2>
            </div>
            {record && <span className="success"><CheckCircle2 size={16} /> Saved in session</span>}
          </header>

          <nav className="tabbar" aria-label="Generated artifacts">
            {tabs.map((tab) => {
              const Icon = tab.icon;
              return (
                <button
                  key={tab.id}
                  type="button"
                  className={activeTab === tab.id ? 'active' : ''}
                  onClick={() => setActiveTab(tab.id)}
                >
                  <Icon size={17} />
                  {tab.label}
                </button>
              );
            })}
          </nav>

          <OutputPanel activeTab={activeTab} result={record?.result} />
        </section>
      </section>
    </main>
  );
}
