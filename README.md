# Joe Gallant Portfolio

A static portfolio for automotive sales and dealership leadership opportunities. The site preserves the original blue/indigo palette, serif headlines, portrait, glass navigation, and card treatments while making Joe’s experience and strengths easier for employers to assess.

## Preview

Run `python3 tools/serve.py` from this folder and visit http://127.0.0.1:4176. The helper binds only to localhost, handles concurrent asset requests, and asks browsers to revalidate edited files. Production remains a static site.

## Files

- `index.html`: introduction, role-specific career highlights, strengths, career history, work examples, reviews, contact options, and seven career dialogs.
- `styles.css`: original visual design.
- `refinements.css`: responsive and accessibility refinements plus the current experience-focused presentation.
- `script.js`: mobile navigation, career focus filters, native career dialogs with previous/next browsing, active section tracking, restrained portrait motion, back-to-top, and copy-email feedback.
- `resume.html` / `resume.css`: readable and printable two-page résumé, with PDF and Word downloads.
- `Joe_Gallant_Resume_2026.pdf` / `Joe_Gallant_Resume_2026.docx`: current résumé in ready-to-send PDF and editable Word formats. Original PDFs remain preserved.
- `tools/resume-content.json` / `tools/build_resume.py`: shared résumé content and generator for the HTML and Word versions.
- `Joe_Gallant.vcf`: personal contact card.
- `assets/`: compiled utilities, local original font families, Font Awesome 6.4.0, and background texture. Font/icon licenses are included. Review avatars retain their original external URLs and fall back to initials if unavailable.

## Current presentation

The user identified the presentation of experience and strengths as the main weakness. The page now leads with sales, F&I, and leadership experience, followed by results linked to their source roles. All four strengths are visible without tab interaction. Career summaries explain the scope and progression of each role, and the dialogs use specific, past-tense descriptions consistent with the résumé.

The career explorer defaults to the full chronology. Sales, F&I, and leadership filters show relevant roles in the same order; previous/next controls follow that selection. Opening a shared link or evidence card outside the selection restores all roles. Closing details returns focus to the original control. Filters appear only when JavaScript is available, so the complete timeline and résumé links remain accessible without it.

The overlapping philosophy and methodology sections are consolidated into one working-approach section. Technology examples explain the dealership needs behind the tools. Three customer reviews appear initially; the remaining three are available through a native disclosure. All six quotes preserve their original wording. The résumé summary follows the same experience-focused positioning.

## Content sources and confirmed facts — October 16, 2026

- User confirmed **20+ years** of experience, automotive sales / dealership leadership as the target, and personal contact details: 616-350-1299 and joegallant@icloud.com.
- Bob Maxey Ford of Howell: April 2026–October 1, 2026, confirmed by the user.
- Mission Ford: December 2024–January 2026. Start from the original résumé; end confirmed by the user.
- Other career facts come from the original résumé and portfolio, reflected in `resume.html`. Role-specific highlights are 30+ monthly vehicle sales and doubled F&I profits at Serra Honda, a centralized BDC serving four locations / five brands / 3,000+ monthly leads at Elder, and 20% Mopar aftermarket sales growth in the Michigan territory. These are historical role outcomes, not current performance claims.
- Practical work descriptions were checked against the Customer Hub, Inventory Flow, and Payment Desk source documentation. They include no private customer or operational records and claim no measured results or employer endorsement.
- Unsupported aggregate revenue and a misattributed Mission Ford profit claim from earlier content were removed.
- The original portrait remains the visual reference. No generated replacement imagery is used.
- `CNAME` is preserved. Changes remain local; nothing has been pushed or deployed. The separate `joe-hub` project was read only.

## Editing

Content edits usually only require HTML changes. When adding utility classes, regenerate the static Tailwind CSS:

```sh
npx --yes tailwindcss@3.4.17 -i ./tools/tailwind-input.css -o ./assets/utilities.css --content ./index.html --minify
```

Keep custom refinements after the generated utilities and original styles. The site does not execute Tailwind’s development CDN in visitors’ browsers.

For résumé edits, update `tools/resume-content.json`, then run `python3 tools/build_resume.py` using a Python environment with `python-docx`. This regenerates `resume.html` and `Joe_Gallant_Resume_2026.docx`; edit `resume.css` for HTML screen/print styling and the builder for Word styling. The PDF uses local Playfair Display and Inter, a compact four-result highlights block, and a single-column career history with 10-point body text. The Word version uses native paragraphs and lists with 10.5-point body text, a serif name heading, and highlighted career results. Both formats contain the same career information, with a shorter highlights presentation in the PDF.

After generating the HTML, print `resume.html` to Letter-size PDF with background graphics, no browser headers/footers, and CSS margins. Replace `Joe_Gallant_Resume_2026.pdf`; confirm two pages and inspect both pages for overlap or clipping. Render the Word file separately and inspect both pages, since its pagination can differ from browser output. Rebuilding HTML and Word alone does not update the PDF.

## Verification

Browser/IAB automation was unavailable. Playwright with installed Chrome checked the local site at **320, 390, 768, 1024, 1100, and 1440 pixels**, with no horizontal page overflow, page-script errors, or failed local asset requests.

Verified all 14 career-detail entry points, all seven dialogs, Escape dismissal and return focus, all four visible strengths, mobile menu navigation, active navigation including Contact at the page bottom, all three project disclosures, the additional-review disclosure, résumé download, and both copy-email success and failure feedback. Strength content and the review disclosure remain usable without JavaScript. All six original review quotes were compared for unchanged text; section anchors resolve and IDs are unique.

Automated axe WCAG A/AA checks reported no violations in 14 states: initial page, all seven career dialogs, expanded reviews, and five main sections. This is browser-based automated evidence, not a claim of physical-device testing or complete accessibility certification. JavaScript syntax and Git whitespace checks passed.

The résumé was subsequently rewritten for sales and dealership leadership opportunities. Page one leads with the 20+ years profile and documented career results, followed by core skills and recent roles. Page two retains earlier leadership experience, the three distinct Serra positions, systems, training, and practical dealership technology work. The user declined to add new performance figures; no new metrics were invented for Mission Ford or Bob Maxey.

Both the PDF and Word file were rendered and visually inspected on all two pages. Text extraction was checked against the shared content for complete roles, dates, contact details, and achievements. The résumé page was checked at 320, 390, 768, and 1440 pixels with no horizontal overflow, script errors, or failed local asset requests. Both file downloads succeeded, and automated axe WCAG A/AA checks reported no violations on the résumé page.

### Visual comparison

The pre-pass implementation was compared directly with the final desktop/mobile screenshots using `view_image`; 1440×1000 desktop and 390×1000 mobile views were inspected. The design identity was retained and the following deliberate changes implement the user’s request to better communicate experience:

| Comparison point | Intentional refinement |
| --- | --- |
| First-viewport copy | “Sales. F&I. Leadership.” and a specific 20+ years introduction replace generic modernization copy. |
| Visual identity | Original blue/indigo gradients, serif wordmark and headlines, portrait crop, glass surfaces, and button families retained. |
| Proof and context | Results are attributed to named roles and open the corresponding career detail. |
| Strengths | Four visible areas replace hidden tab panels; each connects to real experience or practical work. |
| Career layout | A desktop introduction sits beside the full seven-role timeline; mobile stacks both naturally. |
| Section flow | Strengths precede career history; overlapping process copy is consolidated; personal content has a smaller footprint. |
| Typography and responsive behavior | Labels, body text, controls, card spacing, and mobile wrapping were inspected in rendered screenshots. |

No material visual mismatches remained in the inspected states. Temporary browser scripts and screenshots were removed after verification.

## Résumé alignment and presentation refinement — October 16, 2026

The website now gives concrete responsibilities for customer sales, F&I, team leadership, and used-vehicle operations within its original four-card strengths layout. Professional training appears alongside dealership systems. All seven career dialogs contain the résumé's role responsibilities; the timeline uses matching month/year dates and titles. The career section also offers the editable Word résumé. Original colors, fonts, portrait, page sections, and customer review wording are preserved.

Following feedback that the PDF looked plain and crowded, the PDF was restyled with a serif name heading, restrained blue accents, a concise results block, clearer job hierarchy, and separated systems/training sections. Both pages retain clearance above their footers. Font contextual alternates are disabled because Chrome's PDF export otherwise mapped some punctuation to private-use characters; extracted contact details, dates, and all role text now match the source.

Latest validation used Playwright with installed Chrome at `http://127.0.0.1:4176/` because the Browser plugin was not available. The tested flow was homepage → strengths/result/timeline control → corresponding career dialog → Escape and return focus → résumé view/download. All 15 dialog entry points passed, all seven roles matched the résumé, and both downloads succeeded. Widths of 320, 390, 768, 1024, 1100, and 1440 pixels had no page overflow. A narrow-screen heading issue was corrected. Page identity, meaningful content, console health, local assets, unique IDs, and section anchors passed; no error overlays were visible. Automated axe checks reported zero violations on the homepage, all seven dialogs, and the résumé page. PDF and Word passed 54 content checks each; both two-page outputs were rendered and every page visually inspected. These checks cover local Chrome and automated accessibility, not physical devices or other browsers.

Visual comparison confirmed the website's existing palette, portrait, type system, and layout; the deliberate differences are more specific copy, short responsibility lists, professional training, and complete role detail. The PDF deliberately changes typography, highlights, hierarchy, and spacing in response to the user's feedback. Screenshots for this pass are stored outside the repository in the task's `website-resume-refinement` visualization folder. Nothing was pushed or deployed.

## Hiring-manager navigation polish — October 16, 2026

Career titles now use readable mixed-case text within the same timeline design. Each of the seven role dialogs offers a résumé download and a copyable role URL, such as `#career-mission`. Direct role URLs open the matching details; without JavaScript they still target the relevant timeline card. Closing a directly linked role returns to the career section and its card. Ordinary card clicks preserve the current page URL. Clipboard failure displays a selectable address instead of claiming success.

PDF and Word downloads are also available in Contact. The online résumé's controls stay visible while scrolling, with PDF as the primary action and compact mobile labels. The toolbar is excluded from print; résumé facts and the existing downloadable documents were not changed in this pass.

The local Chrome/Playwright check passed all 15 original dialog entry points, all seven direct URLs, reload, browser Back/Forward, Escape dismissal, focus return, clipboard success/failure, downloads, and content without JavaScript. Website widths of 320, 390, 768, 1024, 1100, and 1440 pixels and résumé widths of 320, 390, 768, and 1440 had no horizontal overflow. Automated axe checks reported no violations in the seven dialogs or the résumé. Both print sheets remained Letter size with clearance above their footers. No page-script errors or failed local asset requests occurred. Screenshots are retained outside the repo in the task's `hiring-flow` visualization folder; physical devices and other browsers were not tested. The original colors, typography, portrait, résumé content, career summaries, and customer quotes were preserved.
