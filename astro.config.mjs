// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import starlightImageZoom from 'starlight-image-zoom';
import redirects from './redirects.json' with { type: 'json' };
import { satteri } from '@astrojs/markdown-satteri';
import baseLinks from './src/lib/satteri-base-links.mjs';

// Where the site is served. CI sets these from the GitHub Pages settings; the
// fallbacks are this repository's own Pages site.
const site = process.env.SITE_ORIGIN || 'https://renatorgr.github.io';
const base = process.env.SITE_BASE_PATH || '/AgOpenWeb-Fork-Doc';
const withBase = (path) => base.replace(/\/$/, '') + path;

// Old URLs that only differ from their new URL by letter case would collide on
// case-insensitive file systems; the 404 page redirects those instead.
// Astro serves redirect sources under `base`, but not their destinations.
const pageRedirects = Object.fromEntries(
  Object.entries(redirects)
    .filter(([from, to]) => from.toLowerCase() !== to.toLowerCase())
    .map(([from, to]) => [from, withBase(to)])
);

export default defineConfig({
  site,
  base,
  redirects: pageRedirects,
  markdown: {
    processor: satteri({ hastPlugins: [baseLinks(base)] }),
  },
  integrations: [
    starlight({
      title: 'AgOpenWeb Fork Docs (unofficial)',
      description:
        'What the renatorgr/AgOpenWeb fork adds to the official AgOpenWeb: implements, obstacles, U-turns, steering tests and module programs.',
      logo: { src: './src/assets/logo.png' },
      favicon: '/favicons/favicon.ico',
      head: [
        {
          tag: 'link',
          attrs: {
            rel: 'apple-touch-icon',
            sizes: '180x180',
            href: withBase('/favicons/apple-touch-icon.png'),
          },
        },
        {
          tag: 'link',
          attrs: {
            rel: 'manifest',
            href: withBase('/favicons/site.webmanifest'),
          },
        },
      ],
      social: [
        {
          icon: 'open-book',
          label: 'Official AgOpenWeb docs',
          href: 'https://docs.agopenweb.org',
        },
        {
          icon: 'telegram',
          label: 'Telegram',
          href: 'https://t.me/agopengpsinternational',
        },
        {
          icon: 'github',
          label: 'GitHub',
          href: 'https://github.com/renatorgr/AgOpenWeb',
        },
      ],
      editLink: {
        baseUrl: 'https://github.com/renatorgr/AgOpenWeb-Fork-Doc/edit/main/',
      },
      lastUpdated: true,
      disable404Route: true,
      sidebar: [
        {
          label: 'This fork',
          items: [{ autogenerate: { directory: 'about', collapsed: false } }],
        },
        {
          label: 'Implements',
          items: [
            { autogenerate: { directory: 'implements', collapsed: true } },
          ],
        },
        {
          label: 'Driving the field',
          items: [{ autogenerate: { directory: 'field', collapsed: true } }],
        },
        {
          label: 'Steering',
          items: [{ autogenerate: { directory: 'steering', collapsed: true } }],
        },
        {
          label: 'Screen and reports',
          items: [{ autogenerate: { directory: 'screen', collapsed: true } }],
        },
        {
          label: 'Modules',
          items: [{ autogenerate: { directory: 'modules', collapsed: true } }],
        },
        { label: 'Safety and disclaimer', link: '/safety/' },
      ],
      routeMiddleware: './src/routeData.ts',
      components: {
        MarkdownContent: './src/components/MarkdownContent.astro',
        SocialIcons: './src/components/SocialIcons.astro',
        Banner: './src/components/ForkBanner.astro',
        PageTitle: './src/components/PageTitle.astro',
      },
      customCss: [
        '@fontsource-variable/source-sans-3',
        '@fontsource/barlow-semi-condensed/600.css',
        '@fontsource/barlow-semi-condensed/700.css',
        './src/styles/theme.css',
      ],
      plugins: [starlightImageZoom()],
    }),
  ],
});
