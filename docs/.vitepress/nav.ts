// Bandeau commun aux sites ocots.github.io, ocourses.github.io et oresearchlab.github.io (copie identique dans chacun).
type Self = 'home' | 'courses' | 'research'
const sites = { home: 'https://ocots.github.io', courses: 'https://ocourses.github.io', research: 'https://oresearchlab.github.io' }

export const nav = (lang: 'en' | 'fr', self: Self) => {
  const en = lang === 'en'
  const p = en ? '' : '/fr'
  const to = (s: Self, path = '/') => (s === self ? `${p}${path}` : `${sites[s]}${p}${path}`)
  return [
    { text: en ? 'Home' : 'Accueil', link: to('home') },
    { text: en ? 'Courses' : 'Cours', link: to('courses') },
    { text: en ? 'Research' : 'Recherche', link: to('research') },
    { text: 'CV', link: to('home', '/cv/') },
    { text: en ? 'Links' : 'Liens', items: [
      { text: 'GitHub', link: 'https://github.com/ocots' },
      { text: 'HAL', link: 'https://cv.hal.science/ocots' },
      { text: 'Google Scholar', link: 'https://scholar.google.com/citations?user=JVn4K6UAAAAJ' },
      { text: 'arXiv', link: 'https://arxiv.org/a/0000-0002-4703-4369.html' },
      { text: 'ORCID', link: 'https://orcid.org/0000-0002-4703-4369' },
      { text: 'control-toolbox', link: 'https://control-toolbox.org' },
    ] },
  ]
}
