'use client';
import { useState, useEffect } from 'react';
import { ComposableMap, Geographies, Geography, ZoomableGroup } from 'react-simple-maps';

type Props = {
  stampCountries: string[];
  timelineCountries: string[];
};

const GEO_URL = '/world-110m.json';

export default function WorldMap({ stampCountries, timelineCountries }: Props) {
  const [tooltip, setTooltip] = useState<{ name: string; x: number; y: number } | null>(null);
  const [zoom, setZoom] = useState(1);
  const [center, setCenter] = useState<[number, number]>([10, 20]);

  const stampSet    = new Set(stampCountries);
  const timelineSet = new Set(timelineCountries);

  function getFill(name: string) {
    if (stampSet.has(name))    return 'var(--forest)';
    if (timelineSet.has(name)) return 'var(--map-visited)';
    return 'var(--map-unvisited)';
  }

  return (
    <div className="map-wrap">
      <div className="map-legend">
        <span className="legend-item"><i className="legend-dot" style={{ background: 'var(--forest)' }} /> Stamped</span>
        <span className="legend-item"><i className="legend-dot" style={{ background: 'var(--map-visited)' }} /> Visited</span>
        <span className="legend-item"><i className="legend-dot" style={{ background: 'var(--map-unvisited)' }} /> Not yet</span>
      </div>

      <div className="map-controls">
        <button onClick={() => setZoom(z => Math.min(z * 1.5, 8))} className="map-btn">+</button>
        <button onClick={() => setZoom(z => Math.max(z / 1.5, 1))} className="map-btn">−</button>
        <button onClick={() => { setZoom(1); setCenter([10, 20]); }} className="map-btn map-btn-reset">↺</button>
      </div>

      <ComposableMap
        projectionConfig={{ scale: 147, center }}
        style={{ width: '100%', height: '100%' }}
      >
        <ZoomableGroup
          zoom={zoom}
          center={center}
          onMoveEnd={({ zoom: z, coordinates }: { zoom: number; coordinates: [number, number] }) => {
            setZoom(z);
            setCenter(coordinates);
          }}
        >
          <Geographies geography={GEO_URL}>
            {({ geographies }: { geographies: any[] }) =>
              geographies.map((geo: any) => {
                const name: string = geo.properties.name ?? '';
                return (
                  <Geography
                    key={geo.rsmKey}
                    geography={geo}
                    fill={getFill(name)}
                    stroke="var(--paper)"
                    strokeWidth={0.4}
                    style={{
                      default: { outline: 'none' },
                      hover: { outline: 'none', fill: stampSet.has(name) ? 'var(--rust)' : timelineSet.has(name) ? '#8ab8a0' : '#cec9bc', cursor: 'pointer' },
                      pressed: { outline: 'none' },
                    }}
                    onMouseEnter={(e: React.MouseEvent) => setTooltip({ name, x: e.clientX, y: e.clientY })}
                    onMouseMove={(e: React.MouseEvent) => setTooltip(prev => prev ? { ...prev, x: e.clientX, y: e.clientY } : null)}
                    onMouseLeave={() => setTooltip(null)}
                  />
                );
              })
            }
          </Geographies>
        </ZoomableGroup>
      </ComposableMap>

      {tooltip && (
        <div className="map-tooltip" style={{ left: tooltip.x + 12, top: tooltip.y - 28 }}>
          {tooltip.name}
          {stampSet.has(tooltip.name) && ' ✦'}
        </div>
      )}
    </div>
  );
}
