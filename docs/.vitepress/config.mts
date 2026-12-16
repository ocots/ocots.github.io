import { defineConfig } from 'vitepress'

const links = {
  home: 'https://ocots.github.io/',
  courses: 'https://ocourses.github.io/',
  research: 'https://oresearchlab.github.io/',
}
const external = (en: boolean) => [
  { text: 'GitHub', link: 'https://github.com/ocots' },
  { text: 'HAL', link: 'https://cv.hal.science/ocots' },
]

const nav = (p: string, en: boolean) => [
  { text: en ? 'Home' : 'Accueil', link: `${p}/` },
  { text: en ? 'Courses' : 'Cours', link: links.courses },
  { text: en ? 'Research' : 'Recherche', link: links.research },
  { text: 'CV', link: `${p}/cv/` },
  { text: en ? 'Links' : 'Liens', items: [
    ...external(en),
    { text: 'Google Scholar', link: 'https://scholar.google.com/citations?user=JVn4K6UAAAAJ' },
    { text: 'arXiv', link: 'https://arxiv.org/a/0000-0002-4703-4369.html' },
    { text: 'ORCID', link: 'https://orcid.org/0000-0002-4703-4369' },
    { text: 'control-toolbox', link: 'https://control-toolbox.org' },
  ] },
]

export default defineConfig({
  title: 'Olivier Cots',
  cleanUrls: true,
  head: [['link', { rel: 'icon', href: '/favicon.svg' }]],
  themeConfig: {
    logo: '/favicon.svg',
    socialLinks: [{ icon: 'github', link: 'https://github.com/ocots' }],
    footer: { message: 'IRIT (UMR CNRS 5505) — Toulouse INP-ENSEEIHT', copyright: '© Olivier Cots' },
  },
  locales: {
    root: {
      label: 'English', lang: 'en',
      description: 'Associate professor of applied mathematics — optimal control',
      themeConfig: { nav: nav('', true) },
    },
    fr: {
      label: 'Français', lang: 'fr',
      description: 'Maître de conférences en mathématiques appliquées — contrôle optimal',
      themeConfig: { nav: nav('/fr', false) },
    },
  },
})
