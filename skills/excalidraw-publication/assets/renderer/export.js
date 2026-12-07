import { exportToSvg, loadFromBlob } from '@excalidraw/excalidraw';

const sceneUrl = new URLSearchParams(location.search).get('scene');
const scene = await fetch(sceneUrl).then(response => {
  if (!response.ok) throw new Error('Could not load the local scene.');
  return response.json();
});
const svg = await exportToSvg({
  elements: scene.elements,
  appState: { ...scene.appState, exportBackground: true, exportEmbedScene: true },
  files: scene.files,
  exportPadding: 0,
});
document.getElementById('figure').appendChild(svg);
window.figureSvg = svg.outerHTML;
window.verifyScene = async source => {
  const restored = await loadFromBlob(new Blob([source], { type: 'image/svg+xml' }), null, null);
  const fields = element => [element.id, element.type, element.text, element.strokeColor, element.backgroundColor, element.fileId];
  return JSON.stringify(restored.elements.map(fields)) === JSON.stringify(scene.elements.map(fields)) &&
    Object.keys(scene.files || {}).every(id => restored.files?.[id]?.dataURL === scene.files[id].dataURL);
};
window.figureReady = true;
