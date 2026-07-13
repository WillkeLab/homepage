/**
 * fetch-assets.mjs
 * -----------------
 * One-time migration helper: downloads all images and files from the old
 * WordPress site (willkelab.com) into public/images/ and public/files/.
 *
 * Run once with:   npm run fetch-assets
 *
 * Safe to re-run; existing files are skipped unless --force is passed.
 * After the SiteGround hosting is cancelled this script will stop working,
 * so run it while willkelab.com is still online!
 */

import { mkdir, writeFile, access } from 'node:fs/promises';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const force = process.argv.includes('--force');

const ASSETS = {
  // ---- Branding -----------------------------------------------------------
  'images/logo.png': 'https://willkelab.com/wp-content/uploads/2025/03/Logo4.png',
  'images/logo-footer.png': 'https://willkelab.com/wp-content/uploads/2025/03/Logo2.png',
  // The browser tab icon (WordPress "Site Icon") is served at /favicon.ico
  'favicon.ico': 'https://willkelab.com/favicon.ico',

  // ---- Homepage -----------------------------------------------------------
  // NOTE: the hero image (3D Blender render of the STM) is NOT in the WordPress
  // media library — place it manually at public/images/home/stm-render.png
  'images/home/lab.png': 'https://willkelab.com/wp-content/uploads/2025/04/Lab-1024x576.png',
  'images/home/ybpc2-self-assembly.png': 'https://willkelab.com/wp-content/uploads/2025/04/YbPc2-e1744341882345-1024x724.png',

  // ---- Funding logos ------------------------------------------------------
  'images/funding/erc.png': 'https://willkelab.com/wp-content/uploads/2025/04/ERC.png',
  'images/funding/emmy-noether.png': 'https://willkelab.com/wp-content/uploads/2025/04/ENP.png',
  'images/funding/kit.png': 'https://willkelab.com/wp-content/uploads/2025/04/KITLogo.png',
  'images/funding/bw-stiftung.png': 'https://willkelab.com/wp-content/uploads/2025/04/BWStiftung.png',
  'images/funding/helmholtz.png': 'https://willkelab.com/wp-content/uploads/2025/04/hfa-footer-logo.png',
  'images/funding/db-stiftung.png': 'https://willkelab.com/wp-content/uploads/2025/04/DBStiftung.png',
  'images/funding/iqst.png': 'https://willkelab.com/wp-content/uploads/2025/04/IQST.png',
  'images/funding/vw-stiftung.png': 'https://willkelab.com/wp-content/uploads/2025/08/VW_Stiftung-1.png',

  // ---- Team ---------------------------------------------------------------
  'images/team/alexandra-mohrs.jpeg': 'https://willkelab.com/wp-content/uploads/2026/07/ima_ceba69e-scaled.jpeg',
  'images/team/group-picture.png': 'https://willkelab.com/wp-content/uploads/2025/12/GroupPicture.png',
  'images/team/group-picture-gibli.png': 'https://willkelab.com/wp-content/uploads/2025/12/groupPicture_Gibli.png',
  'images/team/philip-willke.png': 'https://willkelab.com/wp-content/uploads/2025/04/philip_1.png',
  'images/team/johannes-schwenk.jpg': 'https://willkelab.com/wp-content/uploads/2025/05/Portrait-1024x1009.jpg',
  'images/team/wantong-huang.jpg': 'https://willkelab.com/wp-content/uploads/2025/06/Wantong-768x1024.jpg',
  'images/team/kwan-ho-au-yeung.png': 'https://willkelab.com/wp-content/uploads/2025/05/Kwan_Ho_photo.png',
  'images/team/amogh-kinikar.png': 'https://willkelab.com/wp-content/uploads/2025/12/Amogh.png',
  'images/team/mate-stark.png': 'https://willkelab.com/wp-content/uploads/2025/12/Mate.png',
  'images/team/paul-greule.jpg': 'https://willkelab.com/wp-content/uploads/2026/01/Paul-1002x1024.jpg',
  'images/team/jonas-arnold.png': 'https://willkelab.com/wp-content/uploads/2025/12/Jonas.png',
  'images/team/luise-renz.png': 'https://willkelab.com/wp-content/uploads/2025/12/Luise.png',
  'images/team/lovis-hardeweg.jpg': 'https://willkelab.com/wp-content/uploads/2025/06/IMG_3670-683x1024.jpg',
  'images/team/johanna-matusche.jpeg': 'https://willkelab.com/wp-content/uploads/2025/10/Johanna.jpeg',
  'images/team/naomi-remmlinger.jpg': 'https://willkelab.com/wp-content/uploads/2026/03/NR.jpg',
  'images/team/leon-schmidt.jpg': 'https://willkelab.com/wp-content/uploads/2026/03/LS.jpg',
  'images/team/adrian-seiler.jpg': 'https://willkelab.com/wp-content/uploads/2025/09/IMG_6598-768x1024.jpg',

  // ---- Publication thumbnails ---------------------------------------------
  'images/publications/exchange-mediated-spin-electric.png': 'https://willkelab.com/wp-content/uploads/2026/06/MolekuelAufOberflaeche_squared.png',
  'images/publications/electrical-spin-pumping.png': 'https://willkelab.com/wp-content/uploads/2026/05/Figure1-843x1024.png',
  'images/publications/hahn-echo.png': 'https://willkelab.com/wp-content/uploads/2026/05/Figure2-1024x745.png',
  'images/publications/mos2-spin-defects.jpg': 'https://willkelab.com/wp-content/uploads/2026/03/MoS2_Defects.jpg',
  'images/publications/spin-switch.png': 'https://willkelab.com/wp-content/uploads/2025/04/Preprint2025_2.png',
  'images/publications/molecular-ferrimagnets.png': 'https://willkelab.com/wp-content/uploads/2025/04/Preprint2025_1.png',
  'images/publications/kondo-spectroscopy.png': 'https://willkelab.com/wp-content/uploads/2025/10/Paper_ACS_nano.png',
  'images/publications/single-shot-readout.png': 'https://willkelab.com/wp-content/uploads/2025/10/Single-shot-readout-of-the-nuclear-spin-of-an-on-surface-atom.png',
  'images/publications/electron-nucleus-dynamics.png': 'https://willkelab.com/wp-content/uploads/2025/10/Coherent-spin-dynamics-between-electron-and-nucleus-within-a-single-atom-1024x611.png',
  'images/publications/fepc-esr.png': 'https://willkelab.com/wp-content/uploads/2025/10/Electron-spin-resonance-of-single-iron-phthalocyanine-molecules-and-role-of-their-non-localized-spins-in-magnetic-interactions.png',
  'images/publications/coherent-spin-control-molecules.png': 'https://willkelab.com/wp-content/uploads/2025/10/Coherent-Spin-Control-of-Single-Molecules-on-a-Surface-1024x675.png',
  'images/publications/coherent-spin-manipulation-atoms.png': 'https://willkelab.com/wp-content/uploads/2025/10/Coherent-spin-manipulation-of-individual-atoms-on-a-surfac.png',
  'images/publications/single-atom-mri.png': 'https://willkelab.com/wp-content/uploads/2025/10/Magnetic-resonance-imaging-of-single-atoms-on-a-surface.png',
  'images/publications/hyperfine-interaction.png': 'https://willkelab.com/wp-content/uploads/2025/10/Hyperfine-interaction-of-individual-atoms-on-a-surface.png',
  'images/publications/nuclear-polarization.png': 'https://willkelab.com/wp-content/uploads/2025/10/Electrically-controlled-nuclear-polarization-of-individual-atoms.png',
  'images/publications/quantum-coherence-esr.png': 'https://willkelab.com/wp-content/uploads/2025/10/Probing-quantum-coherence-in-single-atom-electron-spin-resonance.png',
  'images/publications/single-atom-magnets.png': 'https://willkelab.com/wp-content/uploads/2025/10/Reading-and-writing-single-atom-magnets.png',

  // ---- Media & Outreach ---------------------------------------------------
  'images/media/oberflaechliche-quantenkontrolle.png': 'https://willkelab.com/wp-content/uploads/2025/12/OberflaechlicheQuantenkontrolle.png',
  'files/vakuum-forschung-praxis-2022-quantenkontrolle.pdf': 'https://willkelab.com/wp-content/uploads/2025/12/Vak-Forsch-Prax-2022-Willke-Oberfl-chliche-Quantenkontrolle.pdf',

  // ---- Research page figures (from the old PHI institute page) -------------
  'images/research/esr-stm-setup.png': 'https://www.phi.kit.edu/img/Figure1_ESRSTM.png',
  'images/research/quantum-sensing.png': 'https://www.phi.kit.edu/img/QuantumSensing.png',
  'images/research/single-atom-mri.png': 'https://www.phi.kit.edu/img/MRI.png',
  'images/research/hyperfine.png': 'https://www.phi.kit.edu/img/Figure2_Hyperfine.png',
  'images/research/coherent-manipulation.png': 'https://www.phi.kit.edu/img/Figure_CoherentManipulaiton.png',

  // ---- Join us ------------------------------------------------------------
  'images/join/jonas-und-lovis.jpg': 'https://willkelab.com/wp-content/uploads/2025/09/Jonas_und_Lovis-768x512.jpg',
  'images/join/advertisement-ba-ma.png': 'https://willkelab.com/wp-content/uploads/2025/12/AdvertisementBaMa-1.png'
};

let ok = 0, skipped = 0, failed = 0;

const HEADERS = {
  // Some hosts (incl. SiteGround) reject requests without browser-like headers
  'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36',
  'Accept': 'image/avif,image/webp,image/png,image/*,application/pdf,*/*;q=0.8',
  'Referer': 'https://willkelab.com/'
};

async function tryFetch(url) {
  const res = await fetch(url, { headers: HEADERS, redirect: 'follow' });
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return Buffer.from(await res.arrayBuffer());
}

for (const [localPath, url] of Object.entries(ASSETS)) {
  const dest = join(root, 'public', localPath);
  if (!force) {
    try { await access(dest); skipped++; console.log(`skip   ${localPath} (exists)`); continue; } catch {}
  }

  // Candidate URLs: the listed one, plus the original full-size upload in case
  // the WordPress scaled variant (…-1024x576.png) doesn't exist (and vice versa).
  const candidates = [url];
  const unsized = url.replace(/-\d+x\d+(\.\w+)$/, '$1');
  if (unsized !== url) candidates.push(unsized);
  const unscaled = url.replace(/-scaled(\.\w+)$/, '$1');
  if (unscaled !== url) candidates.push(unscaled);

  let buf = null, lastErr = null, usedUrl = null;
  for (const candidate of candidates) {
    try { buf = await tryFetch(candidate); usedUrl = candidate; break; }
    catch (err) { lastErr = err; }
  }

  if (buf) {
    await mkdir(dirname(dest), { recursive: true });
    await writeFile(dest, buf);
    ok++;
    console.log(`fetch  ${localPath}${usedUrl !== url ? '  (fallback: ' + usedUrl + ')' : ''}`);
  } else {
    failed++;
    console.error(`FAIL   ${localPath}  <-  ${url}  (${lastErr.message})`);
  }
}

console.log(`\nDone: ${ok} downloaded, ${skipped} skipped, ${failed} failed.`);
if (failed > 0) {
  console.log('Re-run "npm run fetch-assets" to retry failed downloads.');
  process.exitCode = 1;
}
