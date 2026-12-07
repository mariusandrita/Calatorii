import Database from 'better-sqlite3';
import path from 'path';
import fs from 'fs';

const DB_PATH = process.env.DATABASE_URL ?? path.join(process.cwd(), 'data', 'stamps.db');

fs.mkdirSync(path.dirname(DB_PATH), { recursive: true });

let _db: Database.Database | null = null;

function getDb(): Database.Database {
  if (!_db) {
    _db = new Database(DB_PATH);
    _db.pragma('journal_mode = WAL');
    _db.pragma('foreign_keys = ON');
    migrate(_db);
  }
  return _db;
}

function migrate(db: Database.Database) {
  db.exec(`
    CREATE TABLE IF NOT EXISTS stamps (
      id            INTEGER PRIMARY KEY AUTOINCREMENT,
      filename      TEXT    NOT NULL,
      city          TEXT    NOT NULL,
      country       TEXT    NOT NULL,
      continent     TEXT    NOT NULL,
      country_code  TEXT,
      date_visited  TEXT,
      lat           REAL,
      lng           REAL,
      notes         TEXT,
      created_at    TEXT    DEFAULT (datetime('now'))
    );

    CREATE TABLE IF NOT EXISTS timeline_visits (
      id             INTEGER PRIMARY KEY AUTOINCREMENT,
      place_name     TEXT,
      city           TEXT,
      country        TEXT,
      country_code   TEXT,
      lat            REAL,
      lng            REAL,
      start_time     TEXT,
      end_time       TEXT,
      duration_hours REAL,
      source         TEXT    DEFAULT 'google_timeline',
      created_at     TEXT    DEFAULT (datetime('now'))
    );

    CREATE INDEX IF NOT EXISTS idx_stamps_continent ON stamps(continent);
    CREATE INDEX IF NOT EXISTS idx_stamps_country   ON stamps(country);
    CREATE INDEX IF NOT EXISTS idx_tv_country       ON timeline_visits(country);
    CREATE INDEX IF NOT EXISTS idx_tv_start         ON timeline_visits(start_time);
  `);
}

export type Stamp = {
  id: number;
  filename: string;
  city: string;
  country: string;
  continent: string;
  country_code: string | null;
  date_visited: string | null;
  lat: number | null;
  lng: number | null;
  notes: string | null;
  created_at: string;
};

export type TimelineVisit = {
  id: number;
  place_name: string | null;
  city: string | null;
  country: string | null;
  country_code: string | null;
  lat: number | null;
  lng: number | null;
  start_time: string;
  end_time: string | null;
  duration_hours: number | null;
  source: string;
  created_at: string;
};

export type StampStats = {
  total: number;
  countries: number;
  continents: number;
  byContinent: { continent: string; count: number }[];
  byCountry: { country: string; continent: string; count: number }[];
};

export type TimelineStats = {
  totalVisits: number;
  visitedCountries: { country: string; country_code: string | null }[];
  visitsByYear: { year: string; visits: number; countries: number }[];
  topCities: { city: string; country: string; visits: number; total_hours: number }[];
};

export const db = {
  // ── Stamps ────────────────────────────────────────────────────────────────
  getAllStamps(): Stamp[] {
    return getDb()
      .prepare('SELECT * FROM stamps ORDER BY continent, country, city, date_visited')
      .all() as Stamp[];
  },

  getStampById(id: number): Stamp | undefined {
    return getDb().prepare('SELECT * FROM stamps WHERE id = ?').get(id) as Stamp | undefined;
  },

  createStamp(s: Omit<Stamp, 'id' | 'created_at'>): Stamp {
    const info = getDb()
      .prepare(`INSERT INTO stamps
        (filename,city,country,continent,country_code,date_visited,lat,lng,notes)
        VALUES (@filename,@city,@country,@continent,@country_code,@date_visited,@lat,@lng,@notes)`)
      .run(s);
    return getDb().prepare('SELECT * FROM stamps WHERE id=?').get(info.lastInsertRowid) as Stamp;
  },

  updateStamp(id: number, s: Partial<Omit<Stamp, 'id' | 'created_at'>>): Stamp | undefined {
    const sets = Object.keys(s).map(k => `${k}=@${k}`).join(',');
    getDb().prepare(`UPDATE stamps SET ${sets} WHERE id=@id`).run({ ...s, id });
    return getDb().prepare('SELECT * FROM stamps WHERE id=?').get(id) as Stamp | undefined;
  },

  deleteStamp(id: number): void {
    getDb().prepare('DELETE FROM stamps WHERE id=?').run(id);
  },

  getStampStats(): StampStats {
    const d = getDb();
    return {
      total: (d.prepare('SELECT COUNT(*) c FROM stamps').get() as any).c,
      countries: (d.prepare('SELECT COUNT(DISTINCT country) c FROM stamps').get() as any).c,
      continents: (d.prepare('SELECT COUNT(DISTINCT continent) c FROM stamps').get() as any).c,
      byContinent: d.prepare('SELECT continent,COUNT(*) count FROM stamps GROUP BY continent ORDER BY continent').all() as any,
      byCountry: d.prepare('SELECT country,continent,COUNT(*) count FROM stamps GROUP BY country ORDER BY count DESC').all() as any,
    };
  },

  stampFilenameExists(filename: string): boolean {
    return !!(getDb().prepare('SELECT 1 FROM stamps WHERE filename=?').get(filename));
  },

  // ── Timeline ──────────────────────────────────────────────────────────────
  bulkInsertVisits(visits: Omit<TimelineVisit, 'id' | 'created_at'>[]): number {
    const stmt = getDb().prepare(`INSERT INTO timeline_visits
      (place_name,city,country,country_code,lat,lng,start_time,end_time,duration_hours,source)
      VALUES (@place_name,@city,@country,@country_code,@lat,@lng,@start_time,@end_time,@duration_hours,@source)`);
    const tx = getDb().transaction((rows: Omit<TimelineVisit, 'id' | 'created_at'>[]) => {
      for (const r of rows) stmt.run(r);
      return rows.length;
    });
    return tx(visits) as number;
  },

  clearTimeline(): void {
    getDb().prepare('DELETE FROM timeline_visits').run();
  },

  getTimelineStats(): TimelineStats {
    const d = getDb();
    return {
      totalVisits: (d.prepare('SELECT COUNT(*) c FROM timeline_visits').get() as any).c,
      visitedCountries: d.prepare(
        'SELECT DISTINCT country,country_code FROM timeline_visits WHERE country IS NOT NULL ORDER BY country'
      ).all() as any,
      visitsByYear: d.prepare(`
        SELECT strftime('%Y',start_time) year, COUNT(*) visits, COUNT(DISTINCT country) countries
        FROM timeline_visits WHERE start_time IS NOT NULL GROUP BY year ORDER BY year
      `).all() as any,
      topCities: d.prepare(`
        SELECT city,country,COUNT(*) visits,COALESCE(SUM(duration_hours),0) total_hours
        FROM timeline_visits WHERE city IS NOT NULL
        GROUP BY city,country ORDER BY visits DESC LIMIT 25
      `).all() as any,
    };
  },

  getVisitedCountryNames(): { stamps: string[]; timeline: string[] } {
    const d = getDb();
    const stamps = (d.prepare('SELECT DISTINCT country FROM stamps WHERE country IS NOT NULL').all() as any[]).map(r => r.country);
    const timeline = (d.prepare('SELECT DISTINCT country FROM timeline_visits WHERE country IS NOT NULL').all() as any[]).map(r => r.country);
    return { stamps, timeline };
  },
};
