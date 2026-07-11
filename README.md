# WillkeLab Website

Static website of the **WillkeLab — Quantum Systems on Surfaces** research group
(Prof. Philip Willke, Physikalisches Institut, KIT), built with
[Astro](https://astro.build). It replaces the previous WordPress/Elementor site
hosted on SiteGround (willkelab.com).

No CMS, no page builder: the whole site is code + small JSON data files, so it
can be edited by hand or "vibecoded" with an AI assistant. It lives in the
group's KIT GitLab so that any group member can edit and deploy it:
**https://gitlab.kit.edu/kit/phi/willkelab/homepage**

---

## Working in the group GitLab repo (for group members)

Everyone in the group can propose and make changes:

```bash
git clone https://gitlab.kit.edu/kit/phi/willkelab/homepage.git
cd homepage
npm install
npm run dev          # live preview at http://localhost:4321 while you edit
```

Typical edits touch only the data files (see the table below) — e.g. add a new
team member to `src/data/team.json` or a paper to `src/data/publications.json`.
Then:

```bash
git add -A
git commit -m "Add new team member"
git push             # once CI + webspace are set up, this deploys automatically
```

For larger or uncertain changes, push a branch and open a merge request so
someone can review before it goes live.

### First-time repository setup

The project files are already in this folder. To create the git repo and push
it to KIT GitLab, run these once from inside the `homepage/` folder on your
machine (delete the leftover `_git_broken/` folder first — it is a stub from the
automated setup):

```bash
# Windows PowerShell: Remove-Item -Recurse -Force _git_broken
rm -rf _git_broken

git init
git add -A
git commit -m "Initial import: Astro rebuild of the WillkeLab website"
git branch -M main
git remote add origin https://gitlab.kit.edu/kit/phi/willkelab/homepage.git
git push -uf origin main   # requires your KIT (GitLab) login
```

---

## Quick start (on your laptop)

```bash
npm install          # once
npm run fetch-assets # ONCE, while willkelab.com is still online! Downloads all
                     # images/PDFs from the old WordPress site into public/
npm run dev          # local preview at http://localhost:4321
npm run build        # production build -> dist/
```

> **Important:** run `npm run fetch-assets` before cancelling SiteGround —
> it pulls every image (team photos, publication figures, funding logos, the
> outreach PDF) from the old site. Afterwards all assets live in `public/` in
> this repo and the old hosting is no longer needed.

## Where to edit what

| Content                    | File                              |
|----------------------------|-----------------------------------|
| Publications               | `src/data/publications.json`      |
| Team members               | `src/data/team.json`              |
| Software & Tools           | `src/data/software.json`          |
| Media & outreach items     | `src/data/media.json`             |
| Funding logos              | `src/data/funding.json`           |
| Philip Willke CV page      | `src/pages/philipwillke.astro`    |
| Page text/layout           | `src/pages/*.astro`               |
| Design (colors, fonts, …)  | `src/styles/global.css` (design tokens at the top) |
| Navigation, header, footer | `src/layouts/Base.astro`          |

Adding a new paper = add one JSON entry to `publications.json` and drop a
thumbnail into `public/images/publications/`. The homepage automatically shows
the first six entries as "Recent Publications".

URL paths (`/our-team/`, `/publications/`, `/media-outreach/`,
`/join-our-team/`) intentionally match the old WordPress slugs, so existing
links and search results keep working after the domain redirect.

> **Proofread note:** the content in `src/data/*.json` was migrated
> automatically from the old website. Author initials in the publication list
> were partly reconstructed — please skim once for correctness (especially
> author lists, volume/page numbers, and the YouTube link of the last
> media item, which duplicated "How to Move an Atom" on the old site too).

---

## Deployment to SiteGround (interim setup, no WordPress)

The site can run on the existing SiteGround hosting until KIT webspace is
arranged — same repo, nothing changes later except the upload target.

1. **Finish the asset download first**: `npm run fetch-assets` must have
   downloaded everything into `public/` — the images currently live inside
   WordPress (`wp-content/`), which is about to be retired.
2. **Verify locally**: `npm run dev` and click through all pages.
3. **Backup**: in SiteGround *Site Tools → Security → Backups*, create a
   manual backup (keeps WordPress restorable).
4. **Build**: `npm run build` → everything ends up in `dist/`.
5. **Upload**: in *Site Tools → Site → File Manager* (or via SFTP/WinSCP),
   delete the WordPress files in `public_html/` and upload the **contents**
   of `dist/` in their place (the included `.htaccess` comes along
   automatically and handles 404s and old-URL redirects).
6. Done — https://willkelab.com now serves the static site. SSL, domain and
   email at SiteGround keep working unchanged.

**Update workflow from now on:** edit → `npm run build` → upload `dist/`
via File Manager or a WinSCP sync profile. (When moving to KIT later, only
step 5's target changes — or use the prepared GitLab CI.)

## Deployment to KIT (the plan)

Goal: host on KIT infrastructure (free), outside the KIT CMS (WSM) design
restrictions — the same approach as e.g. `etpwww.etp.kit.edu/~ferber/`.

### 1. Get webspace on a KIT web server

Two routes — ask the PHI webmaster / IT admin which one applies:

* **Institute web server**: personal or group webspace on the PHI web server
  (the `~username` style used at ETP). You need SSH/SFTP access and the
  document-root path.
* **SCC virtual web server**: institutes can request a dedicated virtual web
  server from SCC (e.g. `willkelab.phi.kit.edu`), which serves static
  HTML/PHP. Info: https://www.scc.kit.edu/dienste/wsm.php ("Virtuelle
  Webserver" section) — request goes through the institute.

Either way the requirement is minimal: a directory that Apache serves + SSH
access. The site is pure static files, nothing to install on the server.

### 2. The repo is already on KIT GitLab

The project lives at
**https://gitlab.kit.edu/kit/phi/willkelab/homepage** — nothing more to do here.

### 3. Automatic deployment (already prepared)

`.gitlab-ci.yml` in this repo builds the site and rsyncs `dist/` to the web
server on every push to `main`:

1. Create an SSH key pair just for deployment: `ssh-keygen -t ed25519 -f deploy_key -N ""`
2. Append `deploy_key.pub` to `~/.ssh/authorized_keys` on the web server.
3. In GitLab: *Settings → CI/CD → Variables*, add `DEPLOY_HOST`,
   `DEPLOY_USER`, `DEPLOY_PATH`, and `SSH_PRIVATE_KEY` (content of `deploy_key`,
   protected + masked).

From then on: **edit → commit → push → site is live.** (You can also skip
CI entirely and just `npm run build` + upload `dist/` via SFTP/WinSCP.)

KIT reference templates for this workflow:
https://docs.gitlab.kit.edu/en/kit-gitlab-pages/

### 4. If the site lands in a subdirectory

If the final URL is e.g. `https://phiwww.phi.kit.edu/~willke/`, set in
`astro.config.mjs`:

```js
site: 'https://phiwww.phi.kit.edu',
base: '/~willke',
```

and rebuild. (For a dedicated hostname like `willkelab.phi.kit.edu` no `base`
is needed.)

### 5. Redirect willkelab.com & cancel SiteGround

1. **First** run `npm run fetch-assets` (see above) and verify the new site.
2. Keep the **domain registration** willkelab.com (~15 €/yr) but cancel the
   SiteGround **hosting** plan.
3. Set up a redirect from willkelab.com to the new KIT URL. Easiest options:
   * a 301 redirect at the domain registrar / DNS provider (most offer a
     free "domain forwarding" feature), or
   * move DNS to a free provider (e.g. Cloudflare) and add a redirect rule.
4. Update the link on https://www.phi.kit.edu/jobs-willke.php to point to the
   new address.

### Old → new URL mapping

| Old (WordPress)                     | New                      |
|-------------------------------------|--------------------------|
| `/`                                 | `/`                      |
| `/our-team/`                        | `/our-team/`             |
| `/publications/`                    | `/publications/`         |
| `/media-outreach/`                  | `/media-outreach/`       |
| `/join-our-team/`                   | `/join-our-team/`        |

---

## Vibecoding tips

The project is deliberately simple: no TypeScript config, no CSS framework,
no client-side JavaScript except the mobile nav toggle. When asking an AI
assistant for changes, pointing it at `src/styles/global.css` (design) or the
relevant `src/data/*.json` (content) is usually enough context.
