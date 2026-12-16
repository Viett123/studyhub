import { useEffect, useState } from 'react';
export function useRoute() {
  const [h, setH] = useState(location.hash.slice(1) || '/');
  useEffect(() => { const f = () => { setH(location.hash.slice(1) || '/'); }; addEventListener('hashchange', f); return () => removeEventListener('hashchange', f); }, []);
  return h.split('?')[0].split('/').filter(Boolean);
}
export const go = (p: string) => { location.hash = p; };
export const href = (p: string) => '#' + p;
