/**
 * Lets a mouse drag a wide table sideways, for people whose mouse only scrolls up and down.
 * Touch and trackpads already scroll, so they're left alone. A drag never counts as a click on
 * the link or button it started on. `also` is a second place to grab, like the pinned column labels.
 */
export function dragScroll(box: HTMLElement, also?: HTMLElement | null) {
  const grips = also ? [box, also] : [box];
  let from: { x: number; y: number; left: number; id: number; grip: HTMLElement } | undefined;
  let dragging = false;

  const size = () => grips.forEach((g) => g.toggleAttribute('data-drag', box.scrollWidth > box.clientWidth + 1));
  const down = (e: PointerEvent) => {
    const grip = e.currentTarget as HTMLElement;
    // Main mouse button only, and not the scroll bar itself.
    if (e.pointerType !== 'mouse' || e.button !== 0 || !grip.hasAttribute('data-drag')) return;
    if (e.clientY > grip.getBoundingClientRect().top + grip.clientTop + grip.clientHeight) return;
    from = { x: e.clientX, y: e.clientY, left: box.scrollLeft, id: e.pointerId, grip };
  };
  const move = (e: PointerEvent) => {
    if (!from || e.pointerId !== from.id) return;
    const dx = e.clientX - from.x;
    if (!dragging) {
      // Let go of a mostly up-and-down move, so text can still be selected that way.
      if (Math.abs(e.clientY - from.y) > 8 && Math.abs(e.clientY - from.y) > Math.abs(dx)) { from = undefined; return; }
      if (Math.abs(dx) < 5) return;
      dragging = true;
      from.grip.setPointerCapture(from.id);
      grips.forEach((g) => g.setAttribute('data-dragging', ''));
      getSelection()?.removeAllRanges();
    }
    box.scrollLeft = from.left - dx;
  };
  const stopClick = (e: MouseEvent) => { e.preventDefault(); e.stopPropagation(); };
  const end = () => {
    if (dragging) {
      addEventListener('click', stopClick, { capture: true, once: true });
      setTimeout(() => removeEventListener('click', stopClick, { capture: true }));
      grips.forEach((g) => g.removeAttribute('data-dragging'));
    }
    from = undefined;
    dragging = false;
  };
  // Without this the browser picks up the link itself when a drag starts on one.
  const noGhost = (e: DragEvent) => { if (from) e.preventDefault(); };

  const watch = new ResizeObserver(size);
  watch.observe(box);
  if (box.firstElementChild) watch.observe(box.firstElementChild);
  size();
  for (const g of grips) { g.addEventListener('pointerdown', down); g.addEventListener('dragstart', noGhost); }
  addEventListener('pointermove', move);
  addEventListener('pointerup', end);
  addEventListener('pointercancel', end);
  return () => {
    watch.disconnect();
    for (const g of grips) { g.removeEventListener('pointerdown', down); g.removeEventListener('dragstart', noGhost); }
    removeEventListener('pointermove', move);
    removeEventListener('pointerup', end);
    removeEventListener('pointercancel', end);
  };
}
