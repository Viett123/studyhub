# Where the videos live
The online site loads its videos from Cloudflare Pages: project `studyhub-videos`, https://studyhub-videos.pages.dev (address in `web/src/lib/media.ts`). On the laptop, start.bat uses the local files. If Cloudflare fails, the player takes the copy of the site itself, as long as there is one.

- Upload folder on the laptop: `_old/cloudflare-videos` (not in git). It holds `reels/` with every .mp4 and .jpg, plus the files of `tools/videos/`.
- `_worker.js` is needed: Pages alone always sends a whole file, so Safari doesn't play it and chapters can't jump.
- `ca-ULT.mp4` (34 MB) stays on GitHub: the limit is 25 MB per file.

## New videos
1. Copy the new .mp4 and .jpg from `content/media/reels` into `_old/cloudflare-videos/reels`.
2. Cloudflare: Workers & Pages > studyhub-videos > Create a new deployment > drag in the WHOLE folder (a deployment is always the complete set).
3. Check one new video on the address, then push the site.
Creating a project again: use "Continue to Pages", not "Upload your static files" (that makes a Worker and ignores `_worker.js`).
