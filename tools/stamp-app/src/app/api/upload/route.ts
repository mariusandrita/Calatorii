import { NextRequest, NextResponse } from 'next/server';
import path from 'path';
import fs from 'fs';

const STAMPS_DIR = path.join(process.cwd(), 'public', 'stamps');

export async function POST(req: NextRequest) {
  try {
    const formData = await req.formData();
    const file = formData.get('file') as File | null;
    if (!file) return NextResponse.json({ error: 'No file provided' }, { status: 400 });

    const allowed = ['.svg', '.png', '.jpg', '.jpeg', '.webp'];
    const ext = path.extname(file.name).toLowerCase();
    if (!allowed.includes(ext)) {
      return NextResponse.json({ error: `Unsupported file type: ${ext}` }, { status: 400 });
    }

    // Sanitise filename
    const safe = file.name.replace(/[^a-zA-Z0-9._-]/g, '_');
    fs.mkdirSync(STAMPS_DIR, { recursive: true });
    const destPath = path.join(STAMPS_DIR, safe);

    const buffer = Buffer.from(await file.arrayBuffer());
    fs.writeFileSync(destPath, buffer);

    return NextResponse.json({ filename: safe, url: `/stamps/${safe}` }, { status: 201 });
  } catch (e) {
    return NextResponse.json({ error: String(e) }, { status: 500 });
  }
}
