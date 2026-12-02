"""Build the online résumé and editable Word file from shared, factual content."""
from pathlib import Path
import html
import json
import re
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / 'tools/resume-content.json').read_text())
PDF_NAME = 'Joe_Gallant_Resume_2026.pdf'
DOCX_NAME = 'Joe_Gallant_Resume_2026.docx'

def html_text(text):
    return re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', html.escape(text))

def html_list(items):
    return '<ul>' + ''.join('<li>' + html_text(x) + '</li>' for x in items) + '</ul>'

def html_role(role):
    out = f'<article class="experience"><div class="role-heading"><h3>{html_text(role["company"])}</h3><span>{html_text(role["dates"])}</span></div>'
    if 'positions' in role:
        for position in role['positions']:
            out += '<div class="position"><p class="role">' + html_text(position['title']) + ' <span class="position-date">· ' + html_text(position['dates']) + '</span></p>' + html_list(position['bullets']) + '</div>'
    else:
        out += '<p class="role">' + html_text(role['title']) + '</p>' + html_list(role['bullets'])
    return out + '</article>'

def build_html():
    d = DATA
    expertise = '<dl class="expertise">' + ''.join('<div><dt>' + html_text(g['label']) + '</dt><dd>' + html_text(g['skills']) + '</dd></div>' for g in d['expertise_groups']) + '</dl>'
    results = '<ul class="resume-results">' + ''.join('<li><strong class="result-value">' + html_text(r['value']) + '</strong><span class="result-label">' + html_text(r['label']) + '</span><span class="result-context">' + html_text(r['context']) + '</span></li>' for r in d['result_cards']) + '</ul>'
    footer = lambda page: f'<p class="page-footer">Joe Gallant · 616-350-1299 · joegallant@icloud.com <span>{page} / 2</span></p>'
    content = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Joe Gallant — Automotive Sales and Dealership Leadership Résumé</title>
  <meta name="description" content="Joe Gallant’s 20+ years of experience in automotive sales, F&amp;I, sales management, BDC leadership, and dealership operations.">
  <link rel="stylesheet" href="assets/fonts/fonts.css"><link rel="stylesheet" href="resume.css"><link rel="icon" href="favicon.svg" type="image/svg+xml">
</head>
<body>
  <nav class="resume-actions" aria-label="Résumé actions"><a href="index.html">Back to portfolio</a><div><a class="download-primary" href="{PDF_NAME}" download>Download PDF</a><a href="{DOCX_NAME}" download aria-label="Download editable Word résumé">Word copy</a><button type="button" onclick="window.print()">Print</button></div></nav>
  <main>
    <section class="resume-sheet" aria-label="Résumé page 1">
      <header class="resume-header"><div class="identity"><h1>{d['name']}</h1><p class="headline">{d['headline']}</p></div><div class="contact"><p>{d['location']}</p><p><a href="tel:+16163501299">{d['phone']}</a> <span>·</span> <a href="mailto:{d['email']}">{d['email']}</a></p><p><a href="https://www.{d['linkedin']}/">{d['linkedin']}</a></p></div></header>
      <section class="profile" aria-label="Professional profile"><p>{html_text(d['summary'])}</p></section>
      <section class="highlights"><h2>Career Highlights</h2>{results}</section>
      <section><h2>Core Expertise</h2>{expertise}</section>
      <section><h2>Professional Experience</h2>{''.join(html_role(r) for r in d['page1_roles'])}</section>
      {footer(1)}
    </section>
    <section class="resume-sheet" aria-label="Résumé page 2">
      <header class="continued"><p class="continued-name">Joe Gallant</p><p>Professional Experience Continued</p></header>
      {''.join(html_role(r) for r in d['page2_roles'])}
      <div class="credentials"><section class="supporting"><h2>Dealership Systems</h2><p>{html_text(d['systems'])}</p></section><section class="supporting"><h2>Professional Training</h2><p>{'<br>'.join(html_text(x) for x in d['training'])}</p></section></div>
      <section class="supporting"><h2>Applied Dealership Technology</h2><p>{html_text(d['projects'])}</p></section>
      {footer(2)}
    </section>
  </main>
</body>
</html>
'''
    (ROOT / 'resume.html').write_text(content)

def rich(paragraph, text):
    for i, part in enumerate(re.split(r'\*\*(.*?)\*\*', text)):
        run = paragraph.add_run(part)
        if i % 2:
            run.bold = True
    return paragraph

def add_link(paragraph, label, url):
    relation = paragraph.part.relate_to(url, 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink', is_external=True)
    link = OxmlElement('w:hyperlink'); link.set(qn('r:id'), relation)
    run = OxmlElement('w:r'); props = OxmlElement('w:rPr')
    color = OxmlElement('w:color'); color.set(qn('w:val'), '000000'); props.append(color)
    size = OxmlElement('w:sz'); size.set(qn('w:val'), '19'); props.append(size)
    run.append(props); text = OxmlElement('w:t'); text.text = label; run.append(text); link.append(run)
    paragraph._p.append(link)

def heading(doc, title):
    return doc.add_paragraph(title.upper(), style='Heading 1')

def shade(paragraph):
    shading = OxmlElement('w:shd')
    shading.set(qn('w:fill'), 'F3F6FA')
    paragraph._p.get_or_add_pPr().append(shading)

def bullets(doc, items):
    for text in items:
        rich(doc.add_paragraph(style='List Bullet'), text)

def role(doc, data):
    p = doc.add_paragraph(style='Heading 2')
    p.add_run(data['company'])
    p.add_run('\t')
    run = p.add_run(data['dates']); run.bold = False; run.font.size = Pt(9.5)
    if 'positions' in data:
        for position in data['positions']:
            p = doc.add_paragraph(style='Role')
            p.add_run(position['title'])
            run = p.add_run(' · ' + position['dates']); run.bold = False
            bullets(doc, position['bullets'])
    else:
        doc.add_paragraph(data['title'], style='Role')
        bullets(doc, data['bullets'])

def build_docx():
    d = DATA
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Inches(8.5); sec.page_height = Inches(11)
    sec.top_margin = Inches(.5); sec.bottom_margin = Inches(.5)
    sec.left_margin = Inches(.6); sec.right_margin = Inches(.6)
    sec.header_distance = Inches(.2); sec.footer_distance = Inches(.25)
    styles = doc.styles
    for name in ['Normal', 'Title', 'Subtitle', 'Heading 1', 'Heading 2', 'List Bullet']:
        style=styles[name]
        style.font.name='Calibri'; style.font.color.rgb=RGBColor(0,0,0)
        rpr=style.element.get_or_add_rPr(); fonts=rpr.find(qn('w:rFonts'))
        if fonts is not None:
            for attr in ['asciiTheme','hAnsiTheme','eastAsiaTheme','cstheme']:
                fonts.attrib.pop(qn('w:'+attr),None)
        # No inherited decorative title rules.
        ppr=style.element.find(qn('w:pPr'))
        if ppr is not None:
            for el in list(ppr):
                if el.tag==qn('w:pBdr'): ppr.remove(el)
    normal=styles['Normal']; normal.font.size=Pt(10.5)
    normal.paragraph_format.line_spacing=1.1; normal.paragraph_format.space_after=Pt(5)
    normal.paragraph_format.widow_control=True
    title=styles['Title'];title.font.name='Georgia';title.font.size=Pt(32);title.font.bold=True
    title.paragraph_format.space_after=Pt(7);title.paragraph_format.keep_with_next=True
    subtitle=styles['Subtitle'];subtitle.font.size=Pt(11);subtitle.font.bold=True;subtitle.font.italic=False
    subtitle.paragraph_format.space_after=Pt(8);subtitle.paragraph_format.keep_with_next=True
    h1=styles['Heading 1'];h1.font.size=Pt(9);h1.font.bold=True
    h1.paragraph_format.space_before=Pt(13);h1.paragraph_format.space_after=Pt(6);h1.paragraph_format.keep_with_next=True
    h2=styles['Heading 2'];h2.font.size=Pt(11);h2.font.bold=True
    h2.paragraph_format.space_before=Pt(11);h2.paragraph_format.space_after=Pt(3);h2.paragraph_format.keep_with_next=True
    h2.paragraph_format.tab_stops.add_tab_stop(Inches(7.3),WD_TAB_ALIGNMENT.RIGHT)
    if 'Role' not in styles: styles.add_style('Role',1)
    r=styles['Role'];r.base_style=normal;r.font.size=Pt(9.5);r.font.bold=True
    r.paragraph_format.space_after=Pt(4);r.paragraph_format.keep_with_next=True
    bl=styles['List Bullet'];bl.font.size=Pt(10.5)
    bl.paragraph_format.space_after=Pt(4);bl.paragraph_format.line_spacing=1.1
    bl.paragraph_format.left_indent=Pt(11);bl.paragraph_format.first_line_indent=Pt(-11)
    bl.paragraph_format.widow_control=True
    doc.core_properties.title='Joe Gallant Automotive Sales and Dealership Leadership Resume'
    doc.core_properties.subject='Professional experience and career achievements'
    doc.core_properties.author='Joe Gallant';doc.core_properties.keywords='Automotive sales, F&I, dealership leadership, sales management, BDC'
    doc.add_paragraph(d['name'],style='Title')
    doc.add_paragraph(d['headline'],style='Subtitle')
    contact=doc.add_paragraph();contact.paragraph_format.space_after=Pt(2)
    run=contact.add_run(d['location']+' · ');run.font.size=Pt(9.5)
    add_link(contact,d['phone'],'tel:+16163501299');contact.add_run(' · ').font.size=Pt(9.5);add_link(contact,d['email'],'mailto:'+d['email'])
    contact=doc.add_paragraph();contact.paragraph_format.space_after=Pt(3);add_link(contact,d['linkedin'],'https://www.'+d['linkedin']+'/')
    p=rich(doc.add_paragraph(),d['summary']);p.paragraph_format.space_before=Pt(10)
    p=heading(doc,'Career Highlights');shade(p)
    for text in d['highlights']:
        p=rich(doc.add_paragraph(),text);shade(p)
        p.paragraph_format.space_after=Pt(6)
        for run in p.runs:
            if run.bold: run.font.color.rgb=RGBColor.from_string('233D6E')
    heading(doc,'Core Expertise')
    for group in d['expertise_groups']:
        p=rich(doc.add_paragraph(), '**'+group['label']+':** '+group['skills'])
        p.paragraph_format.space_after=Pt(4)
        for run in p.runs: run.font.size=Pt(9.5)
    heading(doc,'Professional Experience')
    for data in d['page1_roles']: role(doc,data)
    p=doc.add_paragraph();p.paragraph_format.space_after=Pt(7);p.paragraph_format.page_break_before=True;p.paragraph_format.keep_with_next=True
    run=p.add_run('Joe Gallant');run.bold=True;run.font.name='Georgia';run.font.size=Pt(17)
    p.add_run('  |  Professional Experience Continued').font.size=Pt(9.5)
    for data in d['page2_roles']: role(doc,data)
    heading(doc,'Systems and Professional Training');rich(doc.add_paragraph(),d['systems'])
    p=doc.add_paragraph();p.add_run('\n'.join(d['training']))
    heading(doc,'Applied Dealership Technology');rich(doc.add_paragraph(),d['projects'])
    footer=sec.footer.paragraphs[0]
    footer.paragraph_format.tab_stops.add_tab_stop(Inches(3.25),WD_TAB_ALIGNMENT.CLEAR)
    footer.paragraph_format.tab_stops.add_tab_stop(Inches(6.5),WD_TAB_ALIGNMENT.CLEAR)
    footer.paragraph_format.tab_stops.add_tab_stop(Inches(7.3),WD_TAB_ALIGNMENT.RIGHT)
    run=footer.add_run('Joe Gallant · 616-350-1299\t');run.font.name='Arial';run.font.size=Pt(8.5)
    field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');footer._p.append(field)
    doc.save(ROOT / DOCX_NAME)

if __name__=='__main__':
    build_html();build_docx()
    print('Built resume.html and '+DOCX_NAME+' from shared content.')
