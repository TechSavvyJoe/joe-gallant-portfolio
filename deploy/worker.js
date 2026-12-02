export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname === 'www.joegallant.me') {
      url.hostname = 'joegallant.me';
      return Response.redirect(url.href, 308);
    }
    return env.ASSETS.fetch(request);
  }
};
