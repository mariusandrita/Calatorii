import { NextResponse } from 'next/server';
import { db } from '@/lib/db';

export async function GET() {
  const { stamps, timeline } = db.getVisitedCountryNames();
  return NextResponse.json({ stampCountries: stamps, timelineCountries: timeline });
}
