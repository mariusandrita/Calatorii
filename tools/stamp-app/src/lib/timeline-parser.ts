import type { TimelineVisit } from './db';
import { COUNTRY_CONTINENT } from './geo-data';

type ParsedVisit = Omit<TimelineVisit, 'id' | 'created_at'>;

// ── Google Semantic Location History (monthly files) ─────────────────────────
// Format: { timelineObjects: [ { placeVisit: {...} }, { activitySegment: {...} } ] }
function parseSemanticHistory(data: any): ParsedVisit[] {
  const objects: any[] = data.timelineObjects ?? [];
  const results: ParsedVisit[] = [];

  for (const obj of objects) {
    const pv = obj.placeVisit;
    if (!pv) continue;

    const loc = pv.location ?? {};
    const dur = pv.duration ?? {};

    const lat = loc.latitudeE7  != null ? loc.latitudeE7  / 1e7 : null;
    const lng = loc.longitudeE7 != null ? loc.longitudeE7 / 1e7 : null;
    const name: string = loc.name ?? '';
    const address: string = loc.address ?? '';

    const { city, country } = extractCityCountry(name, address);
    const country_code = loc.countryCode ?? null;
    const start_time = dur.startTimestamp ?? null;
    const end_time   = dur.endTimestamp   ?? null;
    const duration_hours = computeHours(start_time, end_time);

    if (!start_time) continue;

    results.push({
      place_name: name || null,
      city: city || null,
      country: country || null,
      country_code,
      lat,
      lng,
      start_time,
      end_time,
      duration_hours,
      source: 'google_timeline',
    });
  }
  return results;
}

// ── Newer Google Timeline format (semanticSegments) ───────────────────────────
function parseSemanticSegments(data: any): ParsedVisit[] {
  const segments: any[] = data.semanticSegments ?? [];
  const results: ParsedVisit[] = [];

  for (const seg of segments) {
    const visit = seg.visit;
    if (!visit) continue;

    const top = visit.topCandidate ?? {};
    const place = top.placeLocation ?? {};
    const latE7 = place.latLng?.split(',')[0]?.trim();
    const lngE7 = place.latLng?.split(',')[1]?.trim();
    const lat = latE7 ? parseFloat(latE7) : null;
    const lng = lngE7 ? parseFloat(lngE7) : null;
    const name = top.semanticType ?? '';

    const start_time = seg.startTime ?? null;
    const end_time   = seg.endTime   ?? null;
    const duration_hours = computeHours(start_time, end_time);

    if (!start_time) continue;

    results.push({
      place_name: name || null,
      city: null,
      country: null,
      country_code: null,
      lat,
      lng,
      start_time,
      end_time,
      duration_hours,
      source: 'google_timeline_v2',
    });
  }
  return results;
}

// ── Raw Location History (Records.json) ───────────────────────────────────────
// Not very useful without geocoding, but we at least import the coordinates
function parseRawLocations(data: any): ParsedVisit[] {
  const locations: any[] = data.locations ?? [];
  const results: ParsedVisit[] = [];

  // Cluster into approximate 1-day "stays" — raw location is too granular
  let current: ParsedVisit | null = null;
  let lastTs = 0;

  for (const loc of locations) {
    const ts = loc.timestamp ?? (loc.timestampMs ? new Date(+loc.timestampMs).toISOString() : null);
    if (!ts) continue;
    const lat = loc.latitudeE7  != null ? loc.latitudeE7  / 1e7 : null;
    const lng = loc.longitudeE7 != null ? loc.longitudeE7 / 1e7 : null;
    const t = new Date(ts).getTime();

    if (!current || t - lastTs > 6 * 3600_000) {
      if (current) results.push(current);
      current = {
        place_name: null, city: null, country: null, country_code: null,
        lat, lng, start_time: ts, end_time: ts, duration_hours: 0,
        source: 'google_raw',
      };
    } else {
      current.end_time = ts;
      current.duration_hours = (t - new Date(current.start_time!).getTime()) / 3_600_000;
    }
    lastTs = t;
  }
  if (current) results.push(current);
  return results;
}

// ── Entry point ───────────────────────────────────────────────────────────────
export function parseGoogleTimeline(json: unknown): { visits: ParsedVisit[]; format: string } {
  const data = json as any;

  if (Array.isArray(data?.timelineObjects)) {
    return { visits: parseSemanticHistory(data), format: 'semantic_history' };
  }
  if (Array.isArray(data?.semanticSegments)) {
    return { visits: parseSemanticSegments(data), format: 'semantic_segments_v2' };
  }
  if (Array.isArray(data?.locations)) {
    return { visits: parseRawLocations(data), format: 'raw_locations' };
  }
  return { visits: [], format: 'unknown' };
}

// ── Helpers ───────────────────────────────────────────────────────────────────
function extractCityCountry(name: string, address: string): { city: string; country: string } {
  // Address format: "Street, City, Region, Country" or "City, Country"
  const src = address || name;
  const parts = src.split(',').map(p => p.trim()).filter(Boolean);
  const country = parts.at(-1) ?? '';
  // City is typically the last part before country when address has 3+ parts
  const city = parts.length >= 2 ? parts.at(-2) ?? '' : name;
  return { city, country };
}

function computeHours(start: string | null, end: string | null): number | null {
  if (!start || !end) return null;
  const ms = new Date(end).getTime() - new Date(start).getTime();
  return ms > 0 ? ms / 3_600_000 : null;
}

export function enrichContinent(country: string): string {
  return COUNTRY_CONTINENT[country] ?? 'Other';
}
