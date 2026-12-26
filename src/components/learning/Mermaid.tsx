import type { Mounted } from '@mermaid-js/mermaid-base';
import { useEffect, useRef, useState } from 'react';
import { createFlowchartRenderer } from './flowchart.mjs';

interface MermaidProps {
  chart: string;
  caption?: string;
}

export default function Mermaid({ chart, caption }: MermaidProps) {
  const containerRef = useRef<HTMLDivElement>(null);
  const [error, setError] = useState<string>('');

  useEffect(() => {
    let cancelled = false;
    let diagram: Mounted | undefined;

    async function render() {
      try {
        const mermaid = await createFlowchartRenderer();
        if (cancelled || !containerRef.current) return;
        const id = `mermaid-${Math.random().toString(36).slice(2, 9)}`;
        diagram = mermaid.mount(containerRef.current, chart.trim(), { id, availableWidth: true });
        await diagram.ready;
      } catch (e) {
        if (!cancelled) {
          diagram?.destroy();
          setError(String(e));
        }
      }
    }

    render();
    return () => {
      cancelled = true;
      diagram?.destroy();
    };
  }, [chart]);

  if (error) {
    return (
      <pre style={{ color: '#f87171', fontSize: '0.875rem', padding: '1rem', background: '#1e1e2e', borderRadius: '0.5rem' }}>
        {error}
      </pre>
    );
  }

  return (
    <figure style={{ margin: '1.5rem 0', textAlign: 'center' }}>
      <div ref={containerRef} className="mermaid-chart" />
      {caption && (
        <figcaption style={{ color: 'var(--sl-color-gray-3)', fontSize: '0.875rem', marginTop: '0.5rem', fontStyle: 'italic' }}>
          {caption}
        </figcaption>
      )}
    </figure>
  );
}
