type Props = {
  stamps: number;
  countries: number;
  continents: number;
  timelinePlaces?: number;
};

export default function StatsBar({ stamps, countries, continents, timelinePlaces }: Props) {
  return (
    <div className="stats-bar">
      <div className="stat">
        <span className="stat-value">{stamps}</span>
        <span className="stat-label">{stamps === 1 ? 'stamp' : 'stamps'}</span>
      </div>
      <div className="stat-divider" />
      <div className="stat">
        <span className="stat-value">{countries}</span>
        <span className="stat-label">{countries === 1 ? 'country' : 'countries'}</span>
      </div>
      <div className="stat-divider" />
      <div className="stat">
        <span className="stat-value">{continents}</span>
        <span className="stat-label">{continents === 1 ? 'continent' : 'continents'}</span>
      </div>
      {timelinePlaces != null && timelinePlaces > 0 && (
        <>
          <div className="stat-divider" />
          <div className="stat">
            <span className="stat-value">{timelinePlaces}</span>
            <span className="stat-label">places visited</span>
          </div>
        </>
      )}
    </div>
  );
}
