---
layout: post
title: "Site Migration"
permalink: "/2023/09/19/site-migration/"
date: "2023-09-19 12:48:50"
categories:
  - "uncategorized"
---

<p>This last week I finally moved the equalitytime.co.uk website away from Dreamhost. It's taken a remarkably long time but has been extremely beneficial.</p>



<p>Part of the problem was that we were using Dreamhost to do lots and lots of different things, and many of those programs shared domains or filespace. Picking it apart was tricky.</p>



<p>Everything is running much more nicely now and things are properly isolated:</p>



<ul>
<li>The main equality time site (this one) is running on a Lightsail instance.</li>



<li>White water writers has its own server on AWS that hosts both the website and IMPS</li>



<li>The Open Voice factory has its own server on AWS that hosts both the website and the pageset generation software.</li>
</ul>



<p>Both WWW and OVF have proper staging areas for deployment and run entirely independently (which is particularly good because WWW burns through server credit a lot)</p>



<p>Amazingly we're only paying slightly more than we were before for a vastly superior service.</p>
