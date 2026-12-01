// Tek adres: www.punegork.com ve punegork.pages.dev -> https://punegork.com (301).
// Önizleme dağıtımları (<hash>.punegork.pages.dev) etkilenmez; Cloudflare onlara zaten noindex ekler.
const CANONICAL_HOST = "punegork.com";
const ALIASES = new Set(["www.punegork.com", "punegork.pages.dev"]);

export async function onRequest({ request, next }) {
  const url = new URL(request.url);
  if (ALIASES.has(url.hostname)) {
    url.protocol = "https:";
    url.hostname = CANONICAL_HOST;
    url.port = "";
    return Response.redirect(url.toString(), 301);
  }
  return next();
}
