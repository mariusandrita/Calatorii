import DynamicWorldMap from './DynamicMap';
import { db } from '@/lib/db';

export const dynamic = 'force-dynamic';

export default function MapPage() {
  const { stamps: stampCountries, timeline: timelineCountries } = db.getVisitedCountryNames();

  const visitedCount = new Set([...stampCountries, ...timelineCountries]).size;
  const stampCount   = new Set(stampCountries).size;

  return (
    <main className="map-page">
      <div className="page-eyebrow">World map</div>
      <h1>Where we&apos;ve been.</h1>
      <p className="subtitle">
        {visitedCount} {visitedCount === 1 ? 'country' : 'countries'} visited
        {stampCount > 0 && ` · ${stampCount} with stamps`}
        {timelineCountries.length === 0 && ' · Import your Google Timeline to see all visited countries'}
      </p>
      <DynamicWorldMap stampCountries={stampCountries} timelineCountries={timelineCountries} />
    </main>
  );
}
