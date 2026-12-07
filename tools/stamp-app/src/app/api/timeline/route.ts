import { NextRequest, NextResponse } from 'next/server';
import { db } from '@/lib/db';
import { parseGoogleTimeline } from '@/lib/timeline-parser';

export async function POST(req: NextRequest) {
  try {
    const formData = await req.formData();
    const files = formData.getAll('files') as File[];
    if (!files.length) return NextResponse.json({ error: 'No files provided' }, { status: 400 });

    let totalImported = 0;
    const formats: string[] = [];

    for (const file of files) {
      const text = await file.text();
      let json: unknown;
      try { json = JSON.parse(text); } catch {
        return NextResponse.json({ error: `${file.name} is not valid JSON` }, { status: 400 });
      }
      const { visits, format } = parseGoogleTimeline(json);
      formats.push(format);
      if (visits.length) {
        totalImported += db.bulkInsertVisits(visits);
      }
    }

    const stats = db.getTimelineStats();
    return NextResponse.json({ imported: totalImported, formats, stats });
  } catch (e) {
    return NextResponse.json({ error: String(e) }, { status: 500 });
  }
}

export async function DELETE() {
  db.clearTimeline();
  return new NextResponse(null, { status: 204 });
}

export async function GET() {
  const stats = db.getTimelineStats();
  return NextResponse.json(stats);
}
