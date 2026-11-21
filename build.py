from pathlib import Path
from html import escape
from datetime import datetime
import json

root = Path(__file__).resolve().parent
dist = root / 'docs'
publications = [{'id': 'doubletake',
  'short': 'Double-Take',
  'badge': 'Preprint',
  'title': 'Double-Take: Improving Capacity, Binding, and Selectivity In Long-Context Within Bidirectional Memory',
  'authors': ['Vakul Raghavan', 'Utkarsh Grover', 'Mingyang Mao', 'Chengwen Wang', 'Xiaomin Lin'],
  'venue': 'arXiv preprint, 2026.',
  'url': 'https://arxiv.org/abs/2610.13073',
  'category': 'preprint',
  'arxiv_submission': {'date': '2026-10-09T06:31:57Z',
                       'basis': 'Original arXiv submission',
                       'source': 'https://arxiv.org/abs/2610.13073'},
  'publication_date': {'date': '2026-10-09',
                       'basis': 'Original arXiv posting',
                       'source': 'https://arxiv.org/abs/2610.13073'},
  'metadata_source': 'https://arxiv.org/abs/2610.13073'},
 {'id': 'oracle',
  'short': 'ORACLE',
  'badge': 'Preprint',
  'title': 'ORACLE: Optimizer-Relative Alignment for Constrained LEarning',
  'authors': ['Utkarsh Grover', 'Wyatt Mackey', 'Kaixun Hua', 'J. Morris Chang', 'Xiaomin Lin'],
  'venue': 'arXiv preprint, 2026.',
  'url': 'https://arxiv.org/abs/2610.09040',
  'category': 'preprint',
  'arxiv_submission': {'date': '2026-10-06T19:41:51Z',
                       'basis': 'Original arXiv submission',
                       'source': 'https://arxiv.org/abs/2610.09040'},
  'publication_date': {'date': '2026-10-06',
                       'basis': 'Original arXiv posting',
                       'source': 'https://arxiv.org/abs/2610.09040'},
  'metadata_source': 'https://arxiv.org/abs/2610.09040'},
 {'id': 'depict',
  'short': 'DePICT',
  'badge': 'Preprint',
  'title': 'DePICT: Decision-Preserving Interface for Constrained Downstream Tasks',
  'authors': ['Utkarsh Grover',
              'Ravi Ranjan',
              'Agoritsa Polyzou',
              'Wyatt T. Mackey',
              'J. Morris Chang',
              'Leonardo Bobadilla',
              'Xiaomin Lin'],
  'venue': 'arXiv preprint, 2026.',
  'url': 'https://arxiv.org/abs/2610.03945',
  'category': 'preprint',
  'arxiv_submission': {'date': '2026-10-02T19:00:11Z',
                       'basis': 'Original arXiv submission',
                       'source': 'https://arxiv.org/abs/2610.03945'},
  'publication_date': {'date': '2026-10-02',
                       'basis': 'Original arXiv posting',
                       'source': 'https://arxiv.org/abs/2610.03945'},
  'metadata_source': 'https://arxiv.org/abs/2610.03945'},
 {'id': 'listening',
  'short': 'Listening',
  'badge': 'Interspeech',
  'title': 'Listening with Attention: Entropy-Guided Explainability for Transformer-Based Audio Models',
  'authors': ['Ravi Ranjan', 'Utkarsh Grover', 'Xiaomin Lin', 'Agoritsa Polyzou'],
  'venue': 'Interspeech 2026.',
  'url': 'https://www.isca-archive.org/interspeech_2026/index.html',
  'preprint': 'https://arxiv.org/abs/2606.14647',
  'category': 'conference',
  'publication_date': {'date': '2026-09',
                       'basis': 'Interspeech 2026 proceedings',
                       'source': 'https://www.isca-archive.org/interspeech_2026/index.html'},
  'published_authors': ['Ravi Kumar', 'Utkarsh Grover', 'Xiaomin Lin', 'Agoritsa Polyzou'],
  'arxiv_submission': {'date': '2026-06-12T17:08:42Z',
                       'basis': 'Original arXiv submission',
                       'source': 'https://arxiv.org/abs/2606.14647'},
  'metadata_source': 'https://arxiv.org/abs/2606.14647'},
 {'id': 'gdrift',
  'short': 'G-Drift MIA',
  'badge': 'ICPR',
  'title': 'G-Drift MIA: Membership Inference via Gradient-Induced Feature Drift in LLMs',
  'authors': ['Ravi Ranjan', 'Utkarsh Grover', 'Xiaomin Lin', 'Agoritsa Polyzou'],
  'venue': 'International Conference on Pattern Recognition (ICPR 2026), pp. 359–374.',
  'url': 'https://link.springer.com/chapter/10.1007/978-3-032-31663-9_24',
  'preprint': 'https://arxiv.org/abs/2604.00419',
  'category': 'conference',
  'publication_date': {'date': '2026-08-03',
                       'basis': 'Publisher first-online date',
                       'source': 'https://link.springer.com/chapter/10.1007/978-3-032-31663-9_24'},
  'arxiv_submission': {'date': '2026-04-01T03:01:27Z',
                       'basis': 'Original arXiv submission',
                       'source': 'https://arxiv.org/abs/2604.00419'},
  'metadata_source': 'https://arxiv.org/abs/2604.00419'},
 {'id': 'persa',
  'short': 'PERSA',
  'badge': 'BEA',
  'title': 'PERSA: Reinforcement Learning for Professor-Style Personalized Feedback with LLMs',
  'authors': ['Ravi Ranjan', 'Utkarsh Grover', 'Xiaomin Lin', 'Agoritsa Polyzou'],
  'venue': '21st Workshop on Innovative Use of NLP for Building Educational Applications (BEA 2026), pp. 529–545.',
  'url': 'https://aclanthology.org/2026.bea-1.37/',
  'pdf': 'https://aclanthology.org/2026.bea-1.37.pdf',
  'category': 'conference',
  'publication_date': {'date': '2026-07',
                       'basis': 'ACL proceedings month',
                       'source': 'https://aclanthology.org/2026.bea-1.37/'},
  'published_authors': ['Ravi Kumar', 'Utkarsh Grover', 'Xiaomin Lin', 'Agoritsa Polyzou'],
  'preprint': 'https://arxiv.org/abs/2605.01123',
  'arxiv_submission': {'date': '2026-05-01T21:49:20Z',
                       'basis': 'Original arXiv submission',
                       'source': 'https://arxiv.org/abs/2605.01123'},
  'metadata_source': 'https://arxiv.org/abs/2605.01123'},
 {'id': 'catrag',
  'short': 'CatRAG',
  'badge': 'IJCNN',
  'title': 'CatRAG: Functor-Guided Structural Debiasing with Retrieval Augmentation for Fair LLMs',
  'authors': ['Ravi Ranjan', 'Utkarsh Grover', 'Mayur Akewar', 'Xiaomin Lin', 'Agoritsa Polyzou'],
  'venue': 'International Joint Conference on Neural Networks (IJCNN 2026).',
  'url': 'https://ieeexplore.ieee.org/abstract/document/11729268',
  'preprint': 'https://arxiv.org/abs/2603.21524',
  'category': 'conference',
  'publication_date': {'date': '2026-06',
                       'basis': 'IJCNN 2026 proceedings month',
                       'source': 'https://ieeexplore.ieee.org/abstract/document/11729268'},
  'arxiv_submission': {'date': '2026-03-23T03:33:13Z',
                       'basis': 'Original arXiv submission',
                       'source': 'https://arxiv.org/abs/2603.21524'},
  'metadata_source': 'https://arxiv.org/abs/2603.21524'},
 {'id': 'razor',
  'short': 'RAZOR',
  'badge': 'CVPR Findings',
  'title': 'RAZOR: Ratio-Aware Layer Editing for Targeted Unlearning in Vision Transformers and Diffusion Models',
  'authors': ['Ravi Ranjan', 'Utkarsh Grover', 'Xiaomin Lin', 'Agoritsa Polyzou'],
  'venue': 'IEEE/CVF Conference on Computer Vision and Pattern Recognition Findings, 2026, pp. 7998–8008.',
  'url': 'https://openaccess.thecvf.com/content/CVPR2026F/html/Ranjan_RAZOR_Ratio-Aware_Layer_Editing_for_Targeted_Unlearning_in_Vision_Transformers_CVPRF_2026_paper.html',
  'preprint': 'https://arxiv.org/abs/2603.14819',
  'category': 'conference',
  'publication_date': {'date': '2026-06',
                       'basis': 'CVPR Findings proceedings month',
                       'source': 'https://openaccess.thecvf.com/content/CVPR2026F/html/Ranjan_RAZOR_Ratio-Aware_Layer_Editing_for_Targeted_Unlearning_in_Vision_Transformers_CVPRF_2026_paper.html'},
  'arxiv_submission': {'date': '2026-03-16T04:47:37Z',
                       'basis': 'Original arXiv submission',
                       'source': 'https://arxiv.org/abs/2603.14819'},
  'metadata_source': 'https://arxiv.org/abs/2603.14819'},
 {'id': 'fambench',
  'short': 'FAM-Bench',
  'badge': 'Preprint',
  'title': 'FAM-Bench: Benchmarking Condition-Aware Food-as-Medicine Reasoning in Vision-Language Models',
  'authors': ['Mingyang Mao',
              'Bhargav Rishi Medisetti',
              'Utkarsh Grover',
              'Tanvir Ibrahim',
              'Wenyan Li',
              'Tingting Zhang',
              'Xiaomin Lin'],
  'venue': 'arXiv preprint, 2026.',
  'url': 'https://arxiv.org/abs/2605.31410',
  'category': 'preprint',
  'publication_date': {'date': '2026-05-29',
                       'basis': 'Original arXiv posting',
                       'source': 'https://arxiv.org/abs/2605.31410'},
  'arxiv_submission': {'date': '2026-05-29T15:13:53Z',
                       'basis': 'Original arXiv submission',
                       'source': 'https://arxiv.org/abs/2605.31410'},
  'metadata_source': 'https://arxiv.org/abs/2605.31410'},
 {'id': 'embodied',
  'short': 'Embodied AI',
  'badge': 'Preprint',
  'title': 'Embodied Foundation Models at the Edge: A Survey of Deployment Constraints and Mitigation Strategies',
  'authors': ['Utkarsh Grover',
              'Ravi Ranjan',
              'Mingyang Mao',
              'Trung Tien Dong',
              'Satvik Praveen',
              'Zhenqi Wu',
              'J. Morris Chang',
              'Tinoosh Mohsenin',
              'Yi Sheng',
              'Agoritsa Polyzou',
              'Eiman Kanjo',
              'Xiaomin Lin'],
  'venue': 'arXiv preprint, 2026.',
  'url': 'https://arxiv.org/abs/2603.16952',
  'category': 'preprint',
  'publication_date': {'date': '2026-03-16',
                       'basis': 'Original arXiv posting',
                       'source': 'https://arxiv.org/abs/2603.16952'},
  'arxiv_submission': {'date': '2026-03-16T21:27:03Z',
                       'basis': 'Original arXiv submission',
                       'source': 'https://arxiv.org/abs/2603.16952'},
  'metadata_source': 'https://arxiv.org/abs/2603.16952'},
 {'id': 'position',
  'short': 'Fair LLMs',
  'badge': 'Preprint',
  'title': 'Position: LLMs Must Use Functor-Based and RAG-Driven Bias Mitigation for Fairness',
  'authors': ['Ravi Ranjan', 'Utkarsh Grover', 'Agorista Polyzou'],
  'venue': 'arXiv position paper, 2026.',
  'url': 'https://arxiv.org/abs/2603.07368',
  'category': 'preprint',
  'publication_date': {'date': '2026-03-07',
                       'basis': 'Original arXiv posting',
                       'source': 'https://arxiv.org/abs/2603.07368'},
  'arxiv_submission': {'date': '2026-03-07T22:40:44Z',
                       'basis': 'Original arXiv submission',
                       'source': 'https://arxiv.org/abs/2603.07368'},
  'metadata_source': 'https://arxiv.org/abs/2603.07368'}]
# Order by original arXiv submission, independent of venue dates or revisions.
publications.sort(key=lambda paper: paper['arxiv_submission']['date'], reverse=True)

(root/'publications.json').write_text(json.dumps(publications,ensure_ascii=False,indent=2)+'\n')

def publication(p):
    authors = ', '.join('<strong>'+escape(a)+'</strong>' if a=='Utkarsh Grover' else escape(a) for a in p['authors'])
    primary_url = p.get('preprint', p['url'])
    resources = '<a class="paper-button" href="'+escape(primary_url,quote=True)+'" target="_blank" rel="noopener">arXiv</a>'
    if p['url'] != primary_url: resources += '<a class="paper-button" href="'+escape(p['url'],quote=True)+'" target="_blank" rel="noopener">Published version</a>'
    if p.get('pdf'): resources += '<a class="paper-button" href="'+escape(p['pdf'],quote=True)+'" target="_blank" rel="noopener">Published PDF</a>'
    posted = datetime.fromisoformat(p['arxiv_submission']['date'].replace('Z', '+00:00')).strftime('%d %B %Y').lstrip('0')
    venue = ('arXiv preprint · ' + posted) if p['category']=='preprint' else (p['venue'].rstrip('.') + ' · arXiv: ' + posted)
    return '<li class="publication" id="paper-'+p['id']+'"><div class="paper-thumbnail" aria-hidden="true"><span class="venue-badge">'+p['badge']+'</span><svg viewBox="0 0 80 64" fill="none"><path d="M23 7h25l10 10v40H23z" stroke="currentColor" stroke-width="1.2"/><path d="M48 7v11h10M30 28h21M30 34h21M30 40h21M30 46h13" stroke="currentColor" stroke-width="1.2"/></svg><span class="paper-short">'+p['short']+'</span></div><div class="paper-details"><h4><a href="'+escape(primary_url,quote=True)+'" target="_blank" rel="noopener">'+escape(p['title'])+'</a></h4><p class="authors">'+authors+'</p><p class="venue">'+escape(venue)+'</p><div class="paper-resources">'+resources+'</div></div></li>'

featured_publication_rows='\n'.join(publication(p) for p in publications[:4])
remaining_publication_rows='\n'.join(publication(p) for p in publications[4:])
remaining_publication_count=str(len(publications[4:]))
news_rows=[]
for paper in publications[:3]:
    posted = datetime.fromisoformat(paper['arxiv_submission']['date'].replace('Z', '+00:00')).strftime('%d %b %Y').lstrip('0')
    url = paper.get('preprint', paper['url'])
    news_rows.append('<li><strong><time datetime="'+paper['arxiv_submission']['date'][:10]+'">['+posted+']</time></strong> <a href="'+escape(url,quote=True)+'" target="_blank" rel="noopener">'+escape(paper['short'])+'</a> is available on arXiv.</li>')
papers_by_id = {paper['id']: paper for paper in publications}
# The oral-presentation designation was supplied directly by the user.
# The ISCA proceedings confirm the paper and the September–October event.
listening = papers_by_id['listening']
news_rows.append('<li><strong><time datetime="2026-09">[Sep 2026]</time></strong> <a href="'+escape(listening['preprint'],quote=True)+'" target="_blank" rel="noopener">Listening with Attention</a> — oral presentation at <a href="'+escape(listening['url'],quote=True)+'" target="_blank" rel="noopener">Interspeech 2026</a>.</li>')
gdrift = papers_by_id['gdrift']
news_rows.append('<li><strong><time datetime="2026-08-03">[3 Aug 2026]</time></strong> <a href="'+escape(gdrift['preprint'],quote=True)+'" target="_blank" rel="noopener">G-Drift MIA</a> is published in the <a href="'+escape(gdrift['url'],quote=True)+'" target="_blank" rel="noopener">ICPR 2026 proceedings</a>.</li>')
html='''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#e3d4ba">
  <meta name="description" content="Utkarsh Grover, Ph.D. student in Electrical Engineering at the University of South Florida. Research combining embodied intelligence, constrained optimisation, and trust in ML.">
  <title>Utkarsh Grover | University of South Florida</title>
  <link rel="canonical" href="https://utkarsh-grow123.github.io/">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="styles.css">
  <script src="script.js" defer></script>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<nav class="topbar" aria-label="Main navigation">
  <div class="nav-inner">
    <a href="#home" class="mobile-name">Utkarsh Grover</a>
    <button type="button" class="menu-toggle" aria-expanded="false" aria-controls="nav-links">Menu <svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M2 4h14M2 9h14M2 14h14" fill="none" stroke="currentColor" stroke-width="1.5"/></svg></button>
    <div class="nav-links" id="nav-links">
      <a href="#home" class="active" aria-current="location">Home</a><a href="#news">News</a><a href="#publications">Publications</a><a href="#research-interests">Research Interests</a><a href="#experience">Experience</a><a href="#teaching">Teaching</a><a href="assets/Utkarsh_Grover_Resume.pdf" target="_blank" rel="noopener">Resume</a><a href="#contact">Contact</a>
    </div>
  </div>
</nav>
<div class="wrapper">
  <aside class="profile" aria-label="Profile">
    <img class="avatar" src="assets/utkarsh-grover.jpg" alt="Utkarsh Grover" width="116" height="116">
    <h1>Utkarsh Grover</h1>
    <p class="position">Ph.D. Student</p>
    <div class="affiliation"><p>Electrical Engineering</p><p><a href="https://www.usf.edu/" target="_blank" rel="noopener">University of South Florida</a></p><p class="profile-email"><a href="mailto:utkarshgrover@usf.edu">utkarshgrover@usf.edu</a></p></div>
    <div class="social-links" aria-label="Professional profiles">
      <a href="https://scholar.google.com/citations?hl=en&amp;user=ElaibFQAAAAJ" target="_blank" rel="noopener" aria-label="Google Scholar" title="Google Scholar"><svg width="23" height="23" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="m12 2-12 7 4 2.3V17h2v-4.5L12 16l9-5.2V17h2V9L12 2Zm0 11.7L4 9l8-4.7L20 9l-8 4.7Z"/><path d="M7 16.3v3.5c3.3 2.1 6.7 2.1 10 0v-3.5L12 19l-5-2.7Z"/></svg></a>
      <a href="https://github.com/Utkarsh-grow123" target="_blank" rel="noopener" aria-label="GitHub" title="GitHub"><svg width="21" height="21" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 .8a11.4 11.4 0 0 0-3.6 22.2c.6.1.8-.3.8-.6v-2.2c-3.3.7-4-1.4-4-1.4-.5-1.4-1.3-1.8-1.3-1.8-1.1-.8.1-.8.1-.8 1.2.1 1.8 1.2 1.8 1.2 1.1 1.8 2.8 1.3 3.4 1 .1-.8.4-1.3.8-1.6-2.6-.3-5.4-1.3-5.4-5.7 0-1.3.5-2.3 1.2-3.1-.1-.3-.5-1.5.1-3.1 0 0 1-.3 3.2 1.2a11 11 0 0 1 5.8 0C17.1 4.6 18 4.9 18 4.9c.6 1.6.2 2.8.1 3.1.8.8 1.2 1.8 1.2 3.1 0 4.4-2.8 5.4-5.4 5.7.4.4.8 1.1.8 2.1v3.5c0 .3.2.7.8.6A11.4 11.4 0 0 0 12 .8Z"/></svg></a>
      <a href="https://www.linkedin.com/in/utkarsh-grover-5561881a8/" target="_blank" rel="noopener" aria-label="LinkedIn" title="LinkedIn"><svg width="21" height="21" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.5 2h-17A1.5 1.5 0 0 0 2 3.5v17A1.5 1.5 0 0 0 3.5 22h17a1.5 1.5 0 0 0 1.5-1.5v-17A1.5 1.5 0 0 0 20.5 2ZM8 19H5V9h3v10ZM6.5 7.7a1.7 1.7 0 1 1 0-3.4 1.7 1.7 0 0 1 0 3.4ZM19 19h-3v-4.9c0-1.2 0-2.7-1.7-2.7s-2 1.3-2 2.6v5h-3V9h2.9v1.4h.1a3.2 3.2 0 0 1 2.9-1.6c3.1 0 3.8 2 3.8 4.6V19Z"/></svg></a>
      <a href="mailto:utkarshgrover@usf.edu" aria-label="Email Utkarsh" title="Email"><svg width="22" height="20" viewBox="0 0 24 20" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="2" y="2" width="20" height="16" rx="1"/><path d="m2 3 10 8L22 3"/></svg></a>
    </div>
  </aside>
  <main id="main">
    <section id="home" class="page-section" aria-labelledby="about-heading">
      <h2 id="about-heading">About Me</h2>
      <p>I am a Ph.D. student in the Department of Electrical Engineering at the <a href="https://www.usf.edu/" target="_blank" rel="noopener">University of South Florida</a>, advised by <a href="https://xiaominlin.github.io/" target="_blank" rel="noopener">Prof. Xiaomin Lin</a>. Previously, I earned my M.Sc. in Electrical &amp; Computer Engineering from New York University.</p>
      <p>My research lies at the intersection of <strong>embodied intelligence</strong>, <strong>constrained optimisation</strong>, and <strong>trust in ML</strong>. I am especially interested in developing systems that learn and adapt under resource constraints, while supporting reliable decisions in robotic systems.</p>
      <p>I’m always open to collaborations! Feel free to reach out to me at <a href="mailto:utkarshgrover@usf.edu">utkarshgrover@usf.edu</a>.</p>
    </section>
    <section id="news" class="page-section" aria-labelledby="news-heading">
      <h2 id="news-heading">News</h2>
      <ul class="news-list">
        __NEWS_ROWS__
      </ul>
    </section>
    <section id="publications" class="page-section" aria-labelledby="publications-heading">
      <h2 id="publications-heading">Publications</h2>
      <ul class="publication-list">__FEATURED_PUBLICATION_ROWS__</ul>
      <details class="publication-archive" id="more-publications">
        <summary><span class="archive-closed">Show __REMAINING_PUBLICATION_COUNT__ more papers</span><span class="archive-open">Show fewer papers</span></summary>
        <ul class="publication-list">__REMAINING_PUBLICATION_ROWS__</ul>
      </details>
    </section>
    <section id="research-interests" class="page-section" aria-labelledby="research-interests-heading">
      <h2 id="research-interests-heading">Research Interests</h2>
      <article class="research-interest">
        <h3>Embodied Intelligence</h3>
        <p>Learning methods that integrate perception, reasoning, and action in robotic systems. My research emphasises reliable operation under sensing and computational constraints, with particular interest in efficient adaptation to changing environments.</p>
      </article>
      <article class="research-interest">
        <h3>Constrained Optimisation</h3>
        <p>Optimisation for learning and decision-making under resource and feasibility constraints. My work focuses on aligning optimiser updates with constraint requirements and preserving the information needed for downstream decisions.</p>
      </article>
      <article class="research-interest">
        <h3>Trust in ML</h3>
        <p>Interpretability, fairness, privacy, and targeted unlearning in machine learning. My research examines model behaviour and failure modes, including backdoor detection and bias mitigation, to support reliable deployment of foundation models.</p>
      </article>
    </section>
    <section id="experience" class="page-section" aria-labelledby="experience-heading">
      <h2 id="experience-heading">Experience</h2>
      <article class="experience-entry">
        <h3>Research · ERA Lab, University of South Florida <span class="experience-dates">2025–present</span></h3>
        <p>Research on resource-constrained robotic systems, with an emphasis on sensing, computation, and physical capability trade-offs.</p>
      </article>
      <article class="experience-entry">
        <h3>Research · Florida International University (FIU) <span class="experience-dates">2024–2025</span></h3>
        <p>Studied backdoor detection in neural networks through multi-task learning, gradient constraints, and generalisation analysis.</p>
      </article>
      <article class="experience-entry">
        <h3>Data Scientist · Emonics LLC <span class="experience-dates">Jun 2023–Jun 2024</span></h3>
        <p>Developed credit-risk and fraud-detection models for Synchrony Financial, including statistical validation and model interpretability.</p>
      </article>
      <article class="experience-entry">
        <h3>Research · NYU Video Processing Group <span class="experience-dates">May 2022–May 2023</span></h3>
        <p>Developed depth-estimation and object-detection methods for assistive devices, including 3D obstacle localisation.</p>
      </article>
      <article class="experience-entry">
        <h3>Data Scientist · Staris HR Services <span class="experience-dates">May 2019–Aug 2021</span></h3>
        <p>Built interpretable models for employee attrition, résumé matching, and workforce sentiment analysis.</p>
      </article>
    </section>
    <section id="teaching" class="page-section" aria-labelledby="teaching-heading">
      <h2 id="teaching-heading">Teaching</h2>
      <ul class="teaching-list">
        <li><strong>Fall 2026:</strong> Electrical Systems (TA).</li>
        <li><strong>Spring 2026:</strong> Electrical Systems (TA).</li>
        <li><strong>Fall 2025:</strong> Signals and Systems (TA).</li>
        <li><strong>Fall 2022:</strong> Entrepreneurship (TA).</li>
        <li><strong>Summer 2022:</strong> Entrepreneurship (TA).</li>
      </ul>
    </section>
    <section id="contact" class="page-section" aria-labelledby="contact-heading"><h2 id="contact-heading">Contact</h2><p>Email: <a href="mailto:utkarshgrover@usf.edu">utkarshgrover@usf.edu</a></p><p class="contact-links"><a href="https://scholar.google.com/citations?hl=en&amp;user=ElaibFQAAAAJ" target="_blank" rel="noopener">Google Scholar</a><span aria-hidden="true">·</span><a href="https://github.com/Utkarsh-grow123" target="_blank" rel="noopener">GitHub</a><span aria-hidden="true">·</span><a href="https://www.linkedin.com/in/utkarsh-grover-5561881a8/" target="_blank" rel="noopener">LinkedIn</a><span aria-hidden="true">·</span><a href="assets/Utkarsh_Grover_Resume.pdf" target="_blank" rel="noopener">Resume</a></p></section>
    <footer><span>Utkarsh Grover</span><a href="#home">Back to top</a></footer>
  </main>
</div>
</body>
</html>'''.replace('__FEATURED_PUBLICATION_ROWS__',featured_publication_rows).replace('__REMAINING_PUBLICATION_ROWS__',remaining_publication_rows).replace('__REMAINING_PUBLICATION_COUNT__',remaining_publication_count).replace('__NEWS_ROWS__','\n        '.join(news_rows))
(dist/'index.html').write_text(html)
print(f'Built reference-style draft with {len(publications)} publication records and 3 research interests.')
