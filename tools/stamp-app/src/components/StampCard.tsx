'use client';
import { useState } from 'react';
import type { Stamp } from '@/lib/db';

type Props = { stamp: Stamp; rotation?: number; onDelete?: (id: number) => void };

export default function StampCard({ stamp, rotation = 0, onDelete }: Props) {
  const [hovered, setHovered] = useState(false);
  const [confirmDelete, setConfirmDelete] = useState(false);

  const dateLabel = stamp.date_visited
    ? new Date(stamp.date_visited).toLocaleDateString('en-GB', { month: 'short', year: 'numeric' })
    : null;

  return (
    <div
      className="stamp-wrap"
      style={{ '--rot': `${rotation}deg` } as React.CSSProperties}
      onMouseEnter={() => setHovered(true)}
      onMouseLeave={() => { setHovered(false); setConfirmDelete(false); }}
    >
      <div className={`stamp${hovered ? ' stamp--hover' : ''}`}>
        {/* perforated edges via ::before */}
        <div className="stamp-img-box">
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img
            src={`/stamps/${stamp.filename}`}
            alt={stamp.city}
            className="stamp-img"
            loading="lazy"
          />
        </div>
        <div className="stamp-meta">
          <span className="stamp-city">{stamp.city}</span>
          {dateLabel && <span className="stamp-date">{dateLabel}</span>}
        </div>

        {hovered && onDelete && (
          <div className="stamp-actions">
            {confirmDelete ? (
              <>
                <button className="btn-del-confirm" onClick={() => onDelete(stamp.id)}>Confirm delete</button>
                <button className="btn-cancel" onClick={() => setConfirmDelete(false)}>Cancel</button>
              </>
            ) : (
              <button className="btn-del" onClick={() => setConfirmDelete(true)}>✕</button>
            )}
          </div>
        )}
      </div>
      <div className="stamp-label-below">
        <span className="stamp-country-label">{stamp.country}</span>
      </div>
    </div>
  );
}
