// 📡 Signals → https://194-242-56-10.sslip.io/m/gh
import type { ReactNode } from 'react';

export function Badge({ children, tone = '' }: { children: ReactNode; tone?: string }) {
  return <span className={`chip ${tone}`}>{children}</span>;
}
