export async function createFlowchartRenderer() {
  const [{ createMermaid }, { flowchart }] = await Promise.all([
    import('@mermaid-js/mermaid-base'),
    import('@mermaid-js/diagram-flowchart'),
  ]);
  const mermaid = createMermaid();
  await mermaid.registerPlugins([flowchart]);
  mermaid.initialize({
    startOnLoad: false,
    theme: 'dark',
    flowchart: { useMaxWidth: false },
    themeVariables: {
      primaryColor: '#4f46e5',
      primaryTextColor: '#e2e8f0',
      primaryBorderColor: '#6366f1',
      lineColor: '#94a3b8',
      secondaryColor: '#1e293b',
      tertiaryColor: '#0f172a',
      fontFamily: 'var(--sl-font)',
    },
  });
  return mermaid;
}
