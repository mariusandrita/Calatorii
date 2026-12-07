import { NextRequest, NextResponse } from 'next/server';
import { db } from '@/lib/db';

export async function GET() {
  try {
    const stamps = db.getAllStamps();
    return NextResponse.json(stamps);
  } catch (e) {
    return NextResponse.json({ error: String(e) }, { status: 500 });
  }
}

export async function POST(req: NextRequest) {
  try {
    const body = await req.json();
    const { filename, city, country, continent, country_code, date_visited, lat, lng, notes } = body;
    if (!filename || !city || !country || !continent) {
      return NextResponse.json({ error: 'filename, city, country, continent are required' }, { status: 400 });
    }
    const stamp = db.createStamp({ filename, city, country, continent, country_code: country_code ?? null, date_visited: date_visited ?? null, lat: lat ?? null, lng: lng ?? null, notes: notes ?? null });
    return NextResponse.json(stamp, { status: 201 });
  } catch (e) {
    return NextResponse.json({ error: String(e) }, { status: 500 });
  }
}
