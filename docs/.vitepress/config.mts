import { defineConfig } from 'vitepress'
import { nav } from '../../design-tokens/vitepress/nav'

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
    root: { label: 'English', lang: 'en', description: 'Associate professor of applied mathematics — optimal control', themeConfig: { nav: nav('en', 'home') } },
    fr: { label: 'Français', lang: 'fr', description: 'Maître de conférences en mathématiques appliquées — contrôle optimal', themeConfig: { nav: nav('fr', 'home') } },
  },
})
