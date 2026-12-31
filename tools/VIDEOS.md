# Where the videos live
The online site loads its videos from Cloudflare Pages: project `studyhub-videos`, https://studyhub-videos.pages.dev (address in `web/src/lib/media.ts`). On the laptop, start.bat uses the local files. If Cloudflare fails, the player takes the copy of the site itself, as long as there is one.

- Upload folder on the laptop: `_old/cloudflare-videos` (not in git). It holds `reels/` with every .mp4 and .jpg, plus the files of `tools/videos/`.
- `_worker.js` is needed: Pages alone always sends a whole file, so Safari doesn't play it and chapters can't jump.
- `ca-ULT.mp4` (34 MB) stays on GitHub: the limit is 25 MB per file.

## New videos
1. Put the .mp4 and .jpg into `content/media/reels`, register them, commit.
2. Double-click `publish.bat`. It fills the upload folder, asks the live address which videos are missing (by size), uploads with Cloudflare's tool (wrangler, login in the browser the first time), checks them online, then runs `git push`.
3. By hand, if that fails: Cloudflare > Workers & Pages > studyhub-videos > Create a new deployment > drag in the WHOLE folder (an upload is always the complete set).

Always keep every video on the laptop, in `content/media/reels` and in the upload folder. When the videos leave GitHub, use `git rm --cached`, never delete the files.
Creating a project again: use "Continue to Pages", not "Upload your static files" (that makes a Worker and ignores `_worker.js`).
