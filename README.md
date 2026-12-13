# larkspur

Larkspur Walking Tours runs guided evening walks through old Savannah, and its whole website is the few static pages in `site/`. Search engines found the old site badly: two pages shared one title, a new page went live with no description, and there was no sitemap, so a new tour did not show up in search for weeks.

From now on every push is checked. Each page needs its own title and a description of no more than 160 characters, and when every page passes, a `sitemap.xml` listing the pages is generated and saved back into the repository by the workflow itself, so the sitemap is never out of date.

A fourth page, `site/tours.html`, was added this week by the guides and is not yet checked.
