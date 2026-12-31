import type { APIRoute } from 'astro';
import { getGear } from '../lib/gear';

// Loaded by the saved list and the registry printout. See src/lib/gear.ts.
export const GET: APIRoute = async () => new Response(JSON.stringify(await getGear()), { headers: { 'Content-Type': 'application/json' } });
