'use client';
import Link from 'next/link';
import { usePathname } from 'next/navigation';

const NAV = [
  { href: '/',      label: 'Collection' },
  { href: '/map',   label: 'World Map'  },
  { href: '/stats', label: 'Stats'      },
  { href: '/add',   label: '+ Add'      },
];

export default function Header() {
  const path = usePathname();
  return (
    <header className="header">
      <Link href="/" className="brand">
        Calatorii<span className="brand-dot">.</span>
        <span className="brand-sub">stamps</span>
      </Link>
      <nav className="nav">
        {NAV.map(n => (
          <Link
            key={n.href}
            href={n.href}
            className={`nav-link${path === n.href ? ' active' : ''}${n.label === '+ Add' ? ' nav-add' : ''}`}
          >
            {n.label}
          </Link>
        ))}
      </nav>
    </header>
  );
}
