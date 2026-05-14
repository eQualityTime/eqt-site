---
layout: post
title: "AzuleJoe: why PowerPoint?"
permalink: "/2016/06/27/azulejoe-why-powerpoint/"
date: "2016-06-27 10:00:42"
categories:
  - "azulejoe"
---

<div><img class="alignnone size-large wp-image-5853" src="/wp-content/uploads/2016/06/Lancaster-03-1024x713.jpg" alt="Lancaster 03" width="604" height="421" /></div>
<div></div>
<div>Today we're going to go into a little bit of detail about a choice we made when building our test version of <a href="http://theopenvoicefactory.org/">the Open Voice Factory</a>.</div>
<div></div>
<div>One of the unusual things about the video we put out a few months back is the choice of using PowerPoint to edit AAC pagesets.  We'd like to talk about that in a bit more detail today (there was some technical detail about the process <a href="/5631/2016/01/25/i-cut-the-code-but-i-did-not-cut-the-api/">here</a>).</div>
<div></div>
<div>So why PowerPoint?</div>
<h2>Editing interfaces for AAC devices are hard</h2>
Editing interfaces for AAC devices are hard.  Much much harder than the speech interfaces.  It’s simple to write an AAC device that just makes noises (and many of the apps listed on Apps4AAC are exactly that), it’s much much harder to write a decent editing interface.

So it’s hard to do.  It’s particularly hard to do well.  One reason is  because most people (who in the particular context we are looking at are parents, carers, and so on)  who modify the content on AAC devices have low levels of IT literacy: so the design has to be friendly, intuitive, and ‘risk-free’.  If users think they might potentially break a vitial device then they are unlikely to pick it up at all.
<div>There is also something fundamental about the hardware.  Doing any sort of complex task on a tablet is hard. Tablets are portable, pretty, easy to play with and really good for certain tasks like reading books and browsing the internet.  But there is a reason I’m writing this article on a nice clicky keyboard in front of a monitor - some things are just much easier to do off the device.  This isn’t a new insight - most of the major manufactures have a way of editing the device offline - but it’s still a delicate act to put it back on again.  Of course, you then have to maintain two separate editing interfaces and that’s doubled your problems.</div>
<div></div>
<div><img class="alignnone size-large wp-image-5854" src="/wp-content/uploads/2016/06/Picture2.png" alt="Picture2" width="604" height="453" /></div>
<div></div>
<div><b>So what did we do? </b></div>
<div>I wish we could say we thought carefully about what we needed and came up with a good idea, but in truth I was avoiding even thinking about an editing interface.</div>
<div></div>
<div>I was working on getting the CommuniKate pagesets up and running on the demo and hoping that something would sort itself out.</div>
<div></div>
<div>To make CommuniKate pagesets demos I was looking at the PowerPoint files that Kate was sending me and laboriously writing all of the utterances in by hand.  This was slow and mindless (you can see how it worked in <a href="/5431/2015/10/05/azulejoe-hacking/">the blog post</a> I did at the time)</div>
<div></div>
<div>It occurred to me that PowerPoint had an open format so  it was possible that I could open up the file and extract  utterances automatically.  Five minutes looking at the internals suggested that this was a bad idea,  but a short browse on the internet found  <a href="https://python-pptx.readthedocs.io/en/latest/">python-pttx</a> - a library designed to let python programers work with PowerPoint files.</div>
<div></div>
<div>With a certain amount of work, and a lot of fixing things up afterwards. I wrote a short script in python that extracted most of the text from the PowerPoint and reduced my workload a lot.</div>
<div></div>
<div>After a bit of a think,  it started to occur to me that we could make the PowerPoint parser do a lot more.  I mentioned this to a volunteer coder who managed to write the subtle and complex code that extracted the images from the program.  Suddenly we were cooking with gas.    We could create any AAC pageset we liked just by altering a PowerPoint template, and in a way that was deeply intuitive for our users.</div>
<div></div>
<div>We decided to really commit to this, because we started to understand that we might have a really nice alternative to the standard editing interface.  We put up a <a href="/5631/2016/01/25/i-cut-the-code-but-i-did-not-cut-the-api/">code bounty to extend the library that we were using</a> and when it was completed, we found that there was only tidying up to do before we had something worth showing off.</div>
<div></div>
<div><b>Why we think it’s better</b></div>
<div>We don’t think that all AAC systems should edit the content like this. A lot of the reasons this works really well for us are the results of our general approach rather than this particular feature.</div>
<div></div>
<div>For example, because anyone can upload a PowerPoint file and near-instantly start using the resulting AAC web-app,  it’s clear to anyone that, as long as you keep the old files around, it’s pretty hard to break the system by accident.  This makes it much more fun for people to experiment.  On the other hand, if we were charging users every time the created a web-app, then we’d lose all of that spontaneity.</div>
<div></div>
<div>(there’s also the cynical point that, while it feels wonderful and easy because you are using a free tool.  If you had paid a lot of money for the software and were just handed a Microsoft office template, then you would be forgiven for finding it a little bit <i>cheap</i>)</div>
<div></div>
<div>More to the point, our goal is that everybody has access to AAC, not that everyone has access to <em>our</em> AAC.  If we were focused on profit, then we would have much less motive to make the system so accessible.  In fact, our work will export to the Open Board Format.  So you will both be able to edit files for The Open Voice Factory using a handy PowerPoint template, and be able to edit your files for any device that is compatible with the Open Board Format.</div>
<div></div>
<div></div>
<div></div>
