import { db } from '@/lib/db';
import StampAlbum from '@/components/StampAlbum';
import StatsBar from '@/components/StatsBar';
import SeedBanner from './SeedBanner';

export const dynamic = 'force-dynamic';

export default function HomePage() {
  const stamps = db.getAllStamps();
  const stats  = db.getStampStats();
  const tlStats = db.getTimelineStats();

  return (
    <main>
      <section className="hero">
        <div>
          <div className="page-eyebrow">Personal collection</div>
          <h1 className="hero-title">The<br /><em>collection.</em></h1>
        </div>
        <div className="hero-aside">
          <p className="hero-copy">
            <strong>One stamp per city.</strong> A curated record of every place worth remembering — hand-picked from every journey.
          </p>
          <StatsBar
            stamps={stats.total}
            countries={stats.countries}
            continents={stats.continents}
            timelinePlaces={tlStats.totalVisits}
          />
        </div>
      </section>

      <SeedBanner hasStamps={stamps.length > 0} />
      <StampAlbum initialStamps={stamps} />
    </main>
  );
}
