---
title: "Publications"
layout: publications
sitemap: true
permalink: /publications/
---

<div class="section-kicker" markdown="0">Research output</div>
# Publications

<p class="lead-text" markdown="0">
A selection of the group's work in HCI, accessibility, and mobility. For the complete and
most up-to-date list, see
<a href="https://scholar.google.com/citations?user=Kt5I7wYAAAAJ&hl=de" target="_blank" rel="noopener">Google&nbsp;Scholar</a>.
Group members are shown in <strong>bold</strong>.
</p>

<!-- ---------- Selected ---------- -->
<h2 class="year-heading" markdown="0">★ Selected</h2>
<div class="pub-list" markdown="0">
{% assign selected = site.data.publist | where: "selected", true %}
{% for pub in selected %}
  {% include pub-card.html pub=pub %}
{% endfor %}
</div>

<!-- ---------- All, grouped by year ---------- -->
<h2 class="year-heading" markdown="0">All publications by year</h2>
{% for y in site.data.years %}
  {% assign year_pubs = site.data.publist | where: "year", y.year %}
  {% if year_pubs.size > 0 %}
  <h3 class="year-heading" markdown="0">{{ y.year }}</h3>
  <div class="pub-list" markdown="0">
  {% for pub in year_pubs %}
    {% include pub-card.html pub=pub %}
  {% endfor %}
  </div>
  {% endif %}
{% endfor %}
