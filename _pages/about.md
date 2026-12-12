---
title: "About"
layout: gridlay
sitemap: true
permalink: /about/
---

<div class="section-kicker" markdown="0">About</div>
# About the MATCH Lab

<p class="lead-text" markdown="0">
The <strong>MATCH Lab &amp; Friends</strong> — <em>Mobility, Accessibility, and Computational HCI</em> —
is led by Dr. Mark Colley at the <a href="https://www.ucl.ac.uk/uclic" target="_blank" rel="noopener">UCL
Interaction Centre (UCLIC)</a>. We research how people interact with advanced mobility technologies,
with a focus on accessibility for all users and on building appropriate trust in automation.
</p>

Meet the people behind the lab on the [team page]({{ site.url }}{{ site.baseurl }}/team/), explore
[what we work on]({{ site.url }}{{ site.baseurl }}/research/), or browse our
[publications]({{ site.url }}{{ site.baseurl }}/publications/).

## Group Lead

{% for member in site.data.pi %}
<div class="row" markdown="0">
  <img src="{{ site.url }}{{ site.baseurl }}/images/teampic/{{ member.photo }}" alt="{{ member.name }}" class="img-responsive" width="28%" style="float: left; border-radius: 10px;" />
  <h3>{{ member.name }}</h3>
  <i style="font-size:18px">{{ member.info }}</i><br>

  {% if member.website %}<a href="{{ member.website }}" target="_blank"><i class="fa fa-home fa-2x"></i></a> {% endif %}
  {% if member.email %}<a href="mailto:{{ member.email }}"><i class="fa fa-envelope-square fa-2x"></i></a> {% endif %}
  {% if member.scholar %} <a href="{{ member.scholar }}" target="_blank"><i class="ai ai-google-scholar-square ai-2x"></i></a> {% endif %}
  {% if member.cv %} <a href="{{ member.cv }}" target="_blank"><i class="ai ai-cv-square ai-2x"></i></a> {% endif %}
  {% if member.github %} <a href="{{ member.github }}" target="_blank"><i class="fa fa-github-square fa-2x"></i></a> {% endif %}
  {% if member.researchgate %} <a href="{{ member.researchgate }}" target="_blank"><i class="ai ai-researchgate-square ai-2x"></i></a> {% endif %}

  <p style="margin-top: 14px;">Mark is an Associate Professor in HCI at UCLIC and a Fellow of the Higher
  Education Academy (FHEA). Before joining UCL in 2024, he was a Research Associate at the Institute of
  Media Informatics at Ulm University with Enrico Rukzio. In 2023, he visited the Future Automation
  Research Laboratory at Cornell Tech with Wendy Ju. He completed his PhD, <em>"Calibrating Trust in
  Automated Vehicles"</em>, at Ulm University in 2024. Since then, he has held visiting professorships at
  the University of Tokyo (Canon Foundation Research Fellowship), TU Eindhoven, and TH Ingolstadt. He is
  Senior Editor of Behaviour &amp; Information Technology (from January 2027) and Associate Editor of
  IMWUT, IJHCS, and IEEE Transactions on Human-Machine Systems. His work received an ACM SIGCHI Special
  Recognition, the UCL Computer Science Early Career Researcher of the Year 2025 award, the UCL Open
  Science and Scholarship Award 2026, and multiple paper awards.</p>
</div>
{% endfor %}

## Research agenda

We develop computational methods that adapt interactive systems to individual users. The core method is
human-in-the-loop multi-objective Bayesian optimisation, which searches the design space of an interface
using sparse and noisy ratings from participants. We complement this method with multi-scale models of
user behaviour:

1. **Biomechanical and sensorimotor simulation** in MuJoCo and MyoSuite, including models of physical
   fatigue.
2. **Vision-language model personas** as simulated participants for pilot testing and study design.
3. **City-scale traffic simulation** in SUMO and CARLA to estimate population-level effects of interface
   designs.

Laboratory, VR, and field studies then evaluate the resulting designs on trust, attention, workload,
physical fatigue, and observed behaviour. Our primary application domains are automated vehicles and
accessibility for blind, low-vision, deaf, and hard-of-hearing people. In both domains, design errors are
safety-critical and user capabilities vary widely. We publish software, data, and study materials openly
in line with the FAIR principles.

{% if site.data.awards and site.data.awards.first.name != "x" %}
## Selected awards &amp; honours

{% for award in site.data.awards %}
* {{ award.name }}
{% endfor %}
{% endif %}

{% if site.data.grants and site.data.grants.first.name != "x" %}
## Fellowships &amp; grants

{% for grant in site.data.grants %}
* {{ grant.name }}
{% endfor %}
{% endif %}

## Friends of the lab

The "&amp; Friends" in our name is deliberate — much of our work is collaborative. We are fortunate to
work with outstanding researchers and groups, including:

* <a href="https://tech.cornell.edu/people/wendy-ju/" target="_blank" rel="noopener">Prof. Wendy Ju</a> — Future Automation Research Lab, Cornell Tech
* <a href="https://www.uni-ulm.de/en/in/mi/institut/personal/er/" target="_blank" rel="noopener">Prof. Enrico Rukzio</a> — Institute of Media Informatics, Ulm University
* <a href="https://www-ui.is.s.u-tokyo.ac.jp/~takeo/" target="_blank" rel="noopener">Prof. Takeo Igarashi</a> — User Interface Research Group, University of Tokyo
* <a href="https://debdey.com/" target="_blank" rel="noopener">Dr. Debargha "Dave" Dey</a> — Assistant Professor, Eindhoven University of Technology
* <a href="https://hpi.de/en/research/research-groups/computational-interaction.html" target="_blank" rel="noopener">Prof. Patrick Ebel</a> — Computational Interaction, Hasso Plattner Institute (HPI)
* <a href="https://bazilinskyy.github.io/" target="_blank" rel="noopener">Dr. Pavlo Bazilinskyy</a> — Assistant Professor, Eindhoven University of Technology

## Where to find us

We are part of the [UCL Interaction Centre](https://www.ucl.ac.uk/uclic), 66–72 Gower Street, London.
Get in touch at [m.colley@ucl.ac.uk](mailto:m.colley@ucl.ac.uk), or see our open positions on the
[vacancies page]({{ site.url }}{{ site.baseurl }}/vacancies/).
