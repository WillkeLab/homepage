import { defineConfig } from 'astro/config';

// https://astro.build/config
export default defineConfig({
  // Set this to the final URL once the KIT hosting address is known,
  // e.g. 'https://willkelab.phi.kit.edu' or 'https://www.phi.kit.edu/~willke'
  site: 'https://willkelab.com',

  // If the site will live in a subdirectory (e.g. https://phiwww.phi.kit.edu/~willke/),
  // uncomment and set the base path:
  // base: '/~willke',

  // Old WordPress URLs used trailing slashes (/our-team/); keep that behavior
  trailingSlash: 'ignore',
  build: {
    format: 'directory'
  }
});
