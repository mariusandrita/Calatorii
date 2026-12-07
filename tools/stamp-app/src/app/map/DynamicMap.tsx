'use client';
import dynamic from 'next/dynamic';

const WorldMap = dynamic(() => import('@/components/WorldMap'), {
  ssr: false,
  loading: () => (
    <div className="map-wrap" style={{ display:'flex', alignItems:'center', justifyContent:'center', color:'var(--muted)' }}>
      Loading map…
    </div>
  ),
});

export default function DynamicWorldMap(props: { stampCountries: string[]; timelineCountries: string[] }) {
  return <WorldMap {...props} />;
}
