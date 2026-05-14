---
layout: page
title: "News"
permalink: "/news/"
date: "2020-11-16 09:43:26"
---

<ul class="news-list">
{% for post in site.posts %}
  <li>
    <h2><a href="{{ post.url | relative_url }}">{{ post.title }}</a></h2>
    <p class="news-list__date">{{ post.date | date: "%-d %B %Y" }}</p>
    {% if post.excerpt %}
    <p>{{ post.excerpt | strip_html | truncatewords: 32 }}</p>
    {% endif %}
  </li>
{% endfor %}
</ul>
