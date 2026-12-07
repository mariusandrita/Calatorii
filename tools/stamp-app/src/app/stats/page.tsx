import { db } from '@/lib/db';

export const dynamic = 'force-dynamic';

function fmt(hours: number) {
  if (hours < 24) return `${Math.round(hours)}h`;
  return `${Math.round(hours / 24)}d`;
}

export default function StatsPage() {
  const { stamps, timeline } = { stamps: db.getStampStats(), timeline: db.getTimelineStats() };

  const maxCountryCount = Math.max(...stamps.byCountry.map(c => c.count), 1);
  const maxYearVisits   = Math.max(...timeline.visitsByYear.map(y => y.visits), 1);
  const maxCityVisits   = Math.max(...timeline.topCities.map(c => c.visits), 1);

  return (
    <main className="stats-page">
      <div className="page-eyebrow">Travel data</div>
      <h1>Stats.</h1>

      <div className="stats-grid">

        {/* Stamp totals */}
        <div className="stat-card">
          <h3>Stamps collected</h3>
          <div className="stat-card-big">{stamps.total}</div>
        </div>

        <div className="stat-card">
          <h3>Countries stamped</h3>
          <div className="stat-card-big">{stamps.countries}</div>
        </div>

        <div className="stat-card">
          <h3>Continents stamped</h3>
          <div className="stat-card-big">{stamps.continents}</div>
        </div>

        {/* Stamps by country */}
        {stamps.byCountry.length > 0 && (
          <div className="stat-card" style={{ gridColumn: 'span 2' }}>
            <h3>Stamps by country</h3>
            <ul className="stat-card-list">
              {stamps.byCountry.map(c => (
                <li key={c.country} style={{ flexDirection: 'column', alignItems: 'stretch' }}>
                  <div style={{ display:'flex', justifyContent:'space-between' }}>
                    <span>{c.country}</span>
                    <span style={{ fontWeight:600 }}>{c.count}</span>
                  </div>
                  <div className="bar-wrap">
                    <div className="bar" style={{ width: `${(c.count / maxCountryCount) * 100}%` }} />
                  </div>
                </li>
              ))}
            </ul>
          </div>
        )}

        {/* Timeline stats */}
        {timeline.totalVisits > 0 ? (
          <>
            <div className="stat-card">
              <h3>Places from timeline</h3>
              <div className="stat-card-big">{timeline.totalVisits}</div>
            </div>

            <div className="stat-card">
              <h3>Countries visited (timeline)</h3>
              <div className="stat-card-big">{timeline.visitedCountries.length}</div>
            </div>

            {timeline.visitsByYear.length > 0 && (
              <div className="stat-card" style={{ gridColumn: 'span 2' }}>
                <h3>Travels by year</h3>
                {timeline.visitsByYear.map(y => (
                  <div key={y.year} className="year-row">
                    <span className="year-label">{y.year}</span>
                    <div className="year-bar-wrap">
                      <div className="year-bar" style={{ width: `${(y.visits / maxYearVisits) * 100}%` }} />
                    </div>
                    <span className="year-meta">{y.visits} visits · {y.countries} {y.countries===1?'country':'countries'}</span>
                  </div>
                ))}
              </div>
            )}

            {timeline.topCities.length > 0 && (
              <div className="stat-card" style={{ gridColumn: 'span 2' }}>
                <h3>Top cities (timeline)</h3>
                <ul className="stat-card-list">
                  {timeline.topCities.slice(0, 15).map(c => (
                    <li key={`${c.city}-${c.country}`} style={{ flexDirection:'column', alignItems:'stretch' }}>
                      <div style={{ display:'flex', justifyContent:'space-between', gap:8 }}>
                        <span>{c.city}, <span style={{color:'var(--muted)'}}>{c.country}</span></span>
                        <span style={{ fontWeight:600, flexShrink:0 }}>{c.visits}× · {fmt(c.total_hours)}</span>
                      </div>
                      <div className="bar-wrap">
                        <div className="bar" style={{ width:`${(c.visits/maxCityVisits)*100}%` }} />
                      </div>
                    </li>
                  ))}
                </ul>
              </div>
            )}
          </>
        ) : (
          <div className="stat-card" style={{ gridColumn: 'span 3' }}>
            <h3>Google Timeline</h3>
            <p style={{ color:'var(--muted)', marginTop:8 }}>
              Import your Google Timeline on the <a href="/add" style={{color:'var(--forest)',fontWeight:600}}>Add page</a> to see visit history, top cities, and year-by-year stats.
            </p>
          </div>
        )}
      </div>
    </main>
  );
}
