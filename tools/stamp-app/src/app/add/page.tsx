'use client';
import { useState, useRef, useCallback } from 'react';
import { CONTINENTS, COUNTRY_CONTINENT, inferContinent } from '@/lib/geo-data';

const CONTINENT_OPTIONS = CONTINENTS as unknown as string[];

type UploadState = 'idle' | 'uploading' | 'done' | 'error';
type TimelineState = 'idle' | 'uploading' | 'done' | 'error';

export default function AddPage() {
  // ── Stamp upload ────────────────────────────────────────────────────────────
  const [dragOver, setDragOver]   = useState(false);
  const [preview, setPreview]     = useState<string | null>(null);
  const [filename, setFilename]   = useState<string>('');
  const [stampFile, setStampFile] = useState<File | null>(null);
  const [uploadState, setUploadState] = useState<UploadState>('idle');
  const [uploadErr, setUploadErr] = useState('');
  const fileRef = useRef<HTMLInputElement>(null);

  const [city, setCity]           = useState('');
  const [country, setCountry]     = useState('');
  const [continent, setContinent] = useState('');
  const [dateVisited, setDate]    = useState('');
  const [notes, setNotes]         = useState('');

  // Auto-fill continent when country changes
  function handleCountryChange(val: string) {
    setCountry(val);
    const inferred = inferContinent(val);
    if (inferred !== 'Other') setContinent(inferred);
  }

  function handleFileSelect(file: File) {
    setStampFile(file);
    setFilename(file.name);
    const url = URL.createObjectURL(file);
    setPreview(url);
  }

  const onDrop = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    setDragOver(false);
    const file = e.dataTransfer.files[0];
    if (file) handleFileSelect(file);
  }, []);

  async function submitStamp(e: React.FormEvent) {
    e.preventDefault();
    if (!stampFile || !city || !country || !continent) return;
    setUploadState('uploading');
    setUploadErr('');

    // 1. Upload file
    const form = new FormData();
    form.append('file', stampFile);
    const upRes = await fetch('/api/upload', { method: 'POST', body: form });
    if (!upRes.ok) { setUploadState('error'); setUploadErr((await upRes.json()).error); return; }
    const { filename: savedName } = await upRes.json();

    // 2. Save metadata
    const meta = { filename: savedName, city, country, continent, date_visited: dateVisited || null, notes: notes || null };
    const metaRes = await fetch('/api/stamps', { method: 'POST', headers: { 'Content-Type':'application/json' }, body: JSON.stringify(meta) });
    if (!metaRes.ok) { setUploadState('error'); setUploadErr((await metaRes.json()).error); return; }

    setUploadState('done');
  }

  function resetStampForm() {
    setStampFile(null); setPreview(null); setFilename('');
    setCity(''); setCountry(''); setContinent(''); setDate(''); setNotes('');
    setUploadState('idle'); setUploadErr('');
  }

  // ── Timeline import ─────────────────────────────────────────────────────────
  const [tlFiles, setTlFiles]           = useState<File[]>([]);
  const [tlState, setTlState]           = useState<TimelineState>('idle');
  const [tlResult, setTlResult]         = useState<any>(null);
  const [tlErr, setTlErr]               = useState('');
  const tlRef = useRef<HTMLInputElement>(null);

  async function submitTimeline(e: React.FormEvent) {
    e.preventDefault();
    if (!tlFiles.length) return;
    setTlState('uploading'); setTlErr('');
    const form = new FormData();
    for (const f of tlFiles) form.append('files', f);
    const res = await fetch('/api/timeline', { method: 'POST', body: form });
    if (!res.ok) { setTlState('error'); setTlErr((await res.json()).error); return; }
    setTlResult(await res.json());
    setTlState('done');
  }

  return (
    <main className="add-page">
      <div className="page-eyebrow">Add to collection</div>
      <h1>Add a stamp.</h1>

      <div className="add-grid">
        {/* ── Left: stamp upload ────────────────────────────────────────────── */}
        <div>
          <div className="form-section">
            <h2>Upload stamp</h2>
            {uploadState === 'done' ? (
              <div style={{ textAlign:'center', padding:'32px 0' }}>
                <div style={{ fontSize:'2.4rem', marginBottom:12 }}>✦</div>
                <p style={{ fontWeight:600, marginBottom:20 }}>Stamp saved!</p>
                <div style={{ display:'flex', gap:12, justifyContent:'center' }}>
                  <button className="btn-primary" onClick={resetStampForm}>Add another</button>
                  <a href="/" className="btn-secondary">View collection</a>
                </div>
              </div>
            ) : (
              <form onSubmit={submitStamp}>
                {/* Drop zone */}
                {!preview ? (
                  <div
                    className={`drop-zone${dragOver ? ' drag-over' : ''}`}
                    onDragOver={e => { e.preventDefault(); setDragOver(true); }}
                    onDragLeave={() => setDragOver(false)}
                    onDrop={onDrop}
                    onClick={() => fileRef.current?.click()}
                  >
                    <div className="drop-zone-icon">✦</div>
                    <p><strong>Drop stamp here</strong> or click to browse</p>
                    <p style={{ fontSize:'.78rem', marginTop:6 }}>SVG · PNG · JPG · WebP</p>
                    <input ref={fileRef} type="file" accept=".svg,.png,.jpg,.jpeg,.webp" style={{ display:'none' }}
                      onChange={e => { const f = e.target.files?.[0]; if (f) handleFileSelect(f); }} />
                  </div>
                ) : (
                  <div>
                    {/* eslint-disable-next-line @next/next/no-img-element */}
                    <img src={preview} alt="preview" className="preview-img" />
                    <p style={{ fontSize:'.8rem', color:'var(--muted)', marginBottom:16 }}>{filename}</p>
                    <button type="button" className="btn-secondary" style={{ marginBottom:20 }}
                      onClick={() => { setPreview(null); setStampFile(null); setFilename(''); }}>
                      Change file
                    </button>
                  </div>
                )}

                <div className="form-group" style={{ marginTop:20 }}>
                  <label>City *</label>
                  <input value={city} onChange={e => setCity(e.target.value)} placeholder="e.g. Matera" required />
                </div>
                <div className="form-group">
                  <label>Country *</label>
                  <input value={country} onChange={e => handleCountryChange(e.target.value)} placeholder="e.g. Italy" required list="country-list" />
                  <datalist id="country-list">
                    {Object.keys(COUNTRY_CONTINENT).map(c => <option key={c} value={c} />)}
                  </datalist>
                </div>
                <div className="form-group">
                  <label>Continent *</label>
                  <select value={continent} onChange={e => setContinent(e.target.value)} required>
                    <option value="">Select…</option>
                    {CONTINENT_OPTIONS.map(c => <option key={c} value={c}>{c}</option>)}
                  </select>
                </div>
                <div className="form-group">
                  <label>Date visited</label>
                  <input type="date" value={dateVisited} onChange={e => setDate(e.target.value)} />
                </div>
                <div className="form-group">
                  <label>Notes</label>
                  <textarea value={notes} onChange={e => setNotes(e.target.value)} placeholder="A few words about this place…" />
                </div>

                {uploadErr && <div className="error-msg">{uploadErr}</div>}
                <button type="submit" className="btn-primary" disabled={!stampFile || !city || !country || !continent || uploadState==='uploading'}
                  style={{ width:'100%', justifyContent:'center', marginTop:8 }}>
                  {uploadState === 'uploading' ? 'Saving…' : 'Save stamp'}
                </button>
              </form>
            )}
          </div>
        </div>

        {/* ── Right: timeline import ────────────────────────────────────────── */}
        <div>
          <div className="form-section">
            <h2>Import Google Timeline</h2>
            <p style={{ color:'var(--muted)', fontSize:'.9rem', lineHeight:1.6, marginBottom:20 }}>
              Export your location history from <strong>Google Takeout</strong> → Location History → Semantic Location History.
              Upload one or more monthly JSON files (or the full export) and your travel stats will auto-populate.
            </p>

            {tlState === 'done' && tlResult ? (
              <div className="timeline-result">
                <p><strong>{tlResult.imported}</strong> visits imported</p>
                {tlResult.stats?.visitedCountries?.length > 0 && (
                  <p style={{ marginTop:6 }}>{tlResult.stats.visitedCountries.length} countries found</p>
                )}
                <p style={{ marginTop:6, fontSize:'.8rem', color:'var(--muted)' }}>Format: {tlResult.formats?.join(', ')}</p>
                <div style={{ display:'flex', gap:12, marginTop:16 }}>
                  <a href="/stats" className="btn-primary">View stats</a>
                  <a href="/map"   className="btn-secondary">View map</a>
                </div>
              </div>
            ) : (
              <form onSubmit={submitTimeline}>
                <div
                  className={`drop-zone${dragOver ? ' drag-over' : ''}`}
                  onClick={() => tlRef.current?.click()}
                  style={{ marginBottom:16 }}
                >
                  <div className="drop-zone-icon">📍</div>
                  <p><strong>Drop JSON files here</strong> or click to browse</p>
                  <p style={{ fontSize:'.78rem', marginTop:6 }}>
                    {tlFiles.length
                      ? `${tlFiles.length} file${tlFiles.length > 1 ? 's' : ''} selected`
                      : 'Semantic Location History monthly files'}
                  </p>
                  <input ref={tlRef} type="file" accept=".json" multiple style={{ display:'none' }}
                    onChange={e => setTlFiles(Array.from(e.target.files ?? []))} />
                </div>

                {tlErr && <div className="error-msg">{tlErr}</div>}
                <button type="submit" className="btn-primary" disabled={!tlFiles.length || tlState==='uploading'}
                  style={{ width:'100%', justifyContent:'center' }}>
                  {tlState === 'uploading' ? 'Importing…' : 'Import timeline'}
                </button>
              </form>
            )}

            <div className="section-divider" style={{ margin:'28px 0 20px' }}>How to export</div>
            <ol style={{ paddingLeft:18, color:'var(--muted)', fontSize:'.85rem', lineHeight:1.8 }}>
              <li>Go to <strong style={{color:'var(--ink)'}}>takeout.google.com</strong></li>
              <li>Select only <strong style={{color:'var(--ink)'}}>Location History</strong></li>
              <li>Download → unzip</li>
              <li>Open <code style={{background:'rgba(23,34,29,.08)',padding:'1px 5px',borderRadius:3}}>Takeout/Location History/Semantic Location History/</code></li>
              <li>Upload any monthly JSON files here</li>
            </ol>
          </div>
        </div>
      </div>
    </main>
  );
}
