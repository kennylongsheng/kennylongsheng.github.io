"""Standalone personal pages must not become career-site navigation entries."""
from pathlib import Path
import unittest

from verify_build import Page

ROOT = Path(__file__).resolve().parents[1]
ROUTE = '/Melbourne/'


class PersonalPageTests(unittest.TestCase):
    def test_melbourne_is_standalone_and_unlisted(self):
        path = ROOT / 'Melbourne/index.html'
        self.assertTrue(path.is_file(), 'The requested standalone Melbourne page must exist')
        source = path.read_text()
        self.assertTrue(source.startswith('---\n'))
        _, metadata, html = source.split('---', 2)
        for field in ('layout: null', 'permalink: ' + ROUTE, 'sitemap: false'):
            self.assertIn(field, metadata)
        page = Page(html)
        self.assertEqual(page.documents, 1)
        self.assertEqual(page.lang, 'en')
        robots = [node for node in page.root.find('meta')
                  if node.attrs.get('name', '').lower() == 'robots']
        self.assertEqual(len(robots), 1)
        self.assertIn('noindex', robots[0].attrs.get('content', '').lower())
        self.assertEqual(page.primary_links, [])
        self.assertNotIn('site-header', html)
        self.assertNotIn('assets/main.css', html)
        for day in range(1, 9):
            self.assertIn('day-' + str(day), page.ids)
            self.assertIn('#day-' + str(day), page.links)
        for name in ('index.html', 'zh/index.html', 'resume.markdown',
                     'zh/resume.markdown', 'about.markdown', 'zh/about.markdown',
                     'blog.markdown', 'zh/blog.markdown', '_config.yml',
                     '_includes/header.html', '_includes/footer.html'):
            self.assertNotRegex((ROOT / name).read_text(), r'(?i)/melbourne(?:/|[\s\"\'?#]|$)', name)


if __name__ == '__main__':
    unittest.main()
