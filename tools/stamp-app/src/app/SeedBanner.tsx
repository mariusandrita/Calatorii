'use client';
import { useState } from 'react';

export default function SeedBanner({ hasStamps }: { hasStamps: boolean }) {
  const [state, setState] = useState<'idle' | 'loading' | 'done'>('idle');
  const [result, setResult] = useState<string>('');

  if (hasStamps) return null;

  async function seed() {
    setState('loading');
    const res  = await fetch('/api/seed', { method: 'POST' });
    const data = await res.json();
    setResult(`Imported ${data.added?.length ?? 0} stamps. Refresh to see them.`);
    setState('done');
  }

  return (
    <div className="seed-banner">
      <p>
        {state === 'done'
          ? result
          : <><strong>First run detected.</strong> Import your existing Puglia stamps to get started.</>}
      </p>
      {state !== 'done' && (
        <button className="btn-primary" onClick={seed} disabled={state === 'loading'}>
          {state === 'loading' ? 'Importing…' : 'Import existing stamps'}
        </button>
      )}
      {state === 'done' && (
        <button className="btn-secondary" onClick={() => window.location.reload()}>
          Refresh
        </button>
      )}
    </div>
  );
}
