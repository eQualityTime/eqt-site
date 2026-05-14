---
layout: post
title: "Open Voice Factory Update"
permalink: "/2022/09/26/open-voice-factory-update/"
date: "2022-09-26 10:50:55"
categories:
  - "uncategorized"
---

<p>The Open Voice Factory has had an update, the start of a few we have planned over the next few months. It should be invisible to users - it's mostly been changes to the internals so that things work more efficiently.</p>



<p>In detail - some time ago we added some code that allowed OVF to export pagesets in the <a href="https://www.openboardformat.org/">Open Board Format</a>, a little while later we revamped our user client also use the Open Board Format. However, the internals of the code stuck to the old format and had to do a lot of extra work. The update we released recently has abandoned the old approach in favour of fully committing to the Open Board Format. In the long run this will make it easier to add new features while keeping reliability, but we appreciate it's a pretty boring update right now.</p>



<p></p>
