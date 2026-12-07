import { NextRequest, NextResponse } from 'next/server';
import { db } from '@/lib/db';

export async function GET(_req: NextRequest, { params }: { params: { id: string } }) {
  const stamp = db.getStampById(Number(params.id));
  if (!stamp) return NextResponse.json({ error: 'not found' }, { status: 404 });
  return NextResponse.json(stamp);
}

export async function PATCH(req: NextRequest, { params }: { params: { id: string } }) {
  try {
    const body = await req.json();
    const stamp = db.updateStamp(Number(params.id), body);
    if (!stamp) return NextResponse.json({ error: 'not found' }, { status: 404 });
    return NextResponse.json(stamp);
  } catch (e) {
    return NextResponse.json({ error: String(e) }, { status: 500 });
  }
}

export async function DELETE(_req: NextRequest, { params }: { params: { id: string } }) {
  db.deleteStamp(Number(params.id));
  return new NextResponse(null, { status: 204 });
}
