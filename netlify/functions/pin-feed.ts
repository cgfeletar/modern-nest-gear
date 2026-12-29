// The feeds Pinterest reads: /feeds/strollers.xml, /feeds/carriers.xml and so on.
// Runs on request, so a pin appears on its day without a rebuild.
// On the live site only approved pins whose day has come are listed. On a
// preview deploy every pin is listed, so a batch can be checked before launch.
import data from '../../src/data/pins.json';
import { boards, duePins, postDay, rss, type PinData } from '../../src/lib/pins';

interface FeedContext {
  params?: { file?: string };
  deploy?: { context?: string };
}

export default async (req: Request, context: FeedContext) => {
  const slug = (context.params?.file ?? '').replace(/\.xml$/, '');
  if (!Object.hasOwn(boards, slug)) return new Response('No feed here', { status: 404 });
  const all = data as PinData;
  // Anything that isn't clearly a preview gets the strict list.
  const preview = ['deploy-preview', 'branch-deploy', 'dev'].includes(context.deploy?.context ?? '');
  const items = preview
    ? all.pins.filter((p) => p.board === boards[slug]).map((pin) => ({ pin, day: postDay(pin, all.launchDate) }))
    : duePins(all, boards[slug]);
  return new Response(rss(slug, items, preview ? new URL(req.url).origin : undefined), {
    headers: { 'Content-Type': 'application/rss+xml; charset=utf-8', 'Cache-Control': 'public, max-age=900' },
  });
};

export const config = { path: '/feeds/:file' };
