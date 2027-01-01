// Deployed alone (as _worker.js) to the old Pages project lamsa-agency: permanent redirect to the same path on lamsa-ads.
// Undo: Cloudflare > Workers & Pages > lamsa-agency > Deployments > Rollback to the previous deployment.
export default{fetch(req){const u=new URL(req.url);
  return new Response(null,{status:301,headers:{location:'https://lamsa-ads.pages.dev'+u.pathname+u.search,'cache-control':'public, max-age=3600'}});}};
