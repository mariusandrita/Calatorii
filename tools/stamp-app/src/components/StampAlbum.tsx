'use client';
import { useState, useCallback } from 'react';
import StampCard from './StampCard';
import type { Stamp } from '@/lib/db';

type Props = { initialStamps: Stamp[] };

const ROTATIONS = [-2, 1.5, -1, 2.5, -1.5, 1, -2.5, 0.8];

export default function StampAlbum({ initialStamps }: Props) {
  const [stamps, setStamps] = useState<Stamp[]>(initialStamps);

  const handleDelete = useCallback(async (id: number) => {
    await fetch(`/api/stamps/${id}`, { method: 'DELETE' });
    setStamps(prev => prev.filter(s => s.id !== id));
  }, []);

  // Group: continent → country → stamps
  const grouped = stamps.reduce<Record<string, Record<string, Stamp[]>>>((acc, stamp) => {
    const cont = stamp.continent || 'Other';
    const ctry = stamp.country;
    acc[cont] ??= {};
    acc[cont][ctry] ??= [];
    acc[cont][ctry].push(stamp);
    return acc;
  }, {});

  const continentOrder = ['Europe','Asia','Africa','North America','South America','Oceania','Other'];
  const sortedContinents = Object.keys(grouped).sort(
    (a, b) => continentOrder.indexOf(a) - continentOrder.indexOf(b)
  );

  if (!stamps.length) {
    return (
      <div className="album-empty">
        <div className="album-empty-icon">✦</div>
        <h2>No stamps yet</h2>
        <p>Add your first stamp to start the collection.</p>
        <a href="/add" className="btn-primary">Add a stamp</a>
      </div>
    );
  }

  let globalIdx = 0;

  return (
    <div className="album">
      {sortedContinents.map(continent => (
        <section key={continent} className="album-continent">
          <div className="continent-header">
            <span className="continent-label">{continent}</span>
            <span className="continent-count">{Object.values(grouped[continent]).flat().length} stamps</span>
          </div>

          {Object.entries(grouped[continent]).map(([country, countryStamps]) => (
            <div key={country} className="album-country">
              <h3 className="country-header">
                <span className="country-name">{country}</span>
                <span className="country-divider" />
              </h3>
              <div className="stamp-grid">
                {countryStamps.map(stamp => {
                  const rot = ROTATIONS[globalIdx++ % ROTATIONS.length];
                  return (
                    <StampCard
                      key={stamp.id}
                      stamp={stamp}
                      rotation={rot}
                      onDelete={handleDelete}
                    />
                  );
                })}
              </div>
            </div>
          ))}
        </section>
      ))}
    </div>
  );
}
