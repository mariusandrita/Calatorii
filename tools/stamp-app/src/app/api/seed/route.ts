import { NextResponse } from 'next/server';
import { db } from '@/lib/db';
import { KNOWN_STAMPS } from '@/lib/geo-data';

export async function POST() {
  try {
    const added: string[] = [];
    const skipped: string[] = [];

    for (const s of KNOWN_STAMPS) {
      if (db.stampFilenameExists(s.filename)) {
        skipped.push(s.filename);
      } else {
        db.createStamp({
          filename: s.filename,
          city: s.city,
          country: s.country,
          continent: s.continent,
          country_code: s.country_code,
          date_visited: null,
          lat: s.lat,
          lng: s.lng,
          notes: null,
        });
        added.push(s.filename);
      }
    }

    return NextResponse.json({ added, skipped });
  } catch (e) {
    return NextResponse.json({ error: String(e) }, { status: 500 });
  }
}
