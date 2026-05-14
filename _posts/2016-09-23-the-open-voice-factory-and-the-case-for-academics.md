---
layout: post
title: "The Open Voice Factory and the case for academics"
permalink: "/2016/09/23/the-open-voice-factory-and-the-case-for-academics/"
date: "2016-09-23 10:00:34"
categories:
  - "azulejoe"
---

<img class="alignnone size-large wp-image-5914" src="/wp-content/uploads/2016/09/IMG_5759-1024x576.jpg" alt="img_5759" width="604" height="340" />

We’ve made our hope for <a href="http://theopenvoicefactory.org/">The Open Voice Factory</a> fairly clear in terms of end users: free communication, wherever you are in the world.  However, I thought it was worth taking some time to lay down the strong intellectual case for why it can be a game changer for academics as well.

I used to be a university researcher looking at AAC issues. That design experience stayed with me.  In many ways The Open Voice Factory is setup to provide the tools that I wished I had.  There's at least one project that would have been nine months shorter if we'd have had this in our back pocket.

Let me give you the headlines for why you should be using The Open Voice Factory in your academic projects.

&nbsp;
<h2><strong>Rapid Prototyping - including machine generation!</strong></h2>
The Open Voice Factory takes in PowerPoint documents and converts them to AAC communication systems. This makes it  <em>fast.</em> You can see the speed in real time in the video below.  This makes it really easy to get a research page set off the ground in a hurry.  It also makes it fast to change and easy for groups to work on a new pageset together by using track changes and the rest of Microsoft’s teamwork functions.   Regardless of where you are in the AAC world!

<img class="alignnone size-large wp-image-5896" src="/wp-content/uploads/2016/08/2016-08-09-15.45.32-1024x768.jpg" alt="2016-08-09 15.45.32" width="604" height="453" />

We use the python library Python-pt to read the PowerPoint files.  This means that if you are interested in easily generating content, you can write the code to make your own templates, review them by humans, and the send them into the factory to be finalised.
<h2><strong>Starting with a pageset</strong></h2>
<img class="alignnone size-full wp-image-5880" src="/wp-content/uploads/2016/07/Screen-Shot-2016-07-20-at-15.03.17.png" alt="Screen Shot 2016-07-20 at 15.03.17" width="659" height="499" />

The Open Voice Factory makes use of CommuniKate, the open AAC pageset.  CommuniKate is creative commons license, which means that you can use it as a starting point for any academic project you like - rather than have to create a pageset from scratch.
<h2><strong>Trigger JavaScript within the browser</strong></h2>
At the design level, you design you templates so that they execute pieces of JavaScript when compiled into a speech aid.

Nava Tintarev and I defined four catagories of automatic construction of utterances back in 2011,  here is what we wrote for the first two.
<blockquote><em>Inferred input</em>

Inferred input is defined as utterances that can be generated from examination of previous user utterances. Thus, if a device registered the phrase “Hello Mary” and later “Thank you Mary” it would be reasonable to deduce that the user had spent some time with an individual called Mary and so the phrase “Today I spent time with Mary” could be added to the list of available phrases (later, of course, becoming “Yesterday I spent time with Mary”,

<em>Network-based input</em>

Network-based input is defined as new utterances that can be determined by access to information over the Internet, or some other information portal. An example is talking about the weather - phrases such as “It’s very warm today”, “It’s going to rain tomorrow”, and “It snowed on Sunday!”. Also included are observations about recent media: “On YouTube I watched a video called ‘the Four Chord Song’ ”.</blockquote>
Almost all of those examples are extremely difficult to perform with mainstream AAC devices.  They are also trivial to put together for a programmer using the Open Voice Factory.

This is partly because the code is open - you can simply clone and change the relevant code from the GitHub repository and just insert the code that does what you want. It’s also because you can, effectively, embed your own JavaScript functions within the PowerPoint documents that you create for The Open Voice Factory.  Full control of the content using a mature programming language.
<h2> Impact</h2>
<img class="alignnone size-large wp-image-5919" src="/wp-content/uploads/2016/09/intro-bg-1024x585.jpg" alt="intro-bg" width="604" height="345" />

A particular buzzword for the UK, if you use The Open Voice Factory for our AAC research, you might write some code, maybe contribute some pagesets as part of the project. That code will be merged into the Factory’s trunk, and will go towards helping people long before the journal reviewers get around to looking at your paper.  You’ll have made lives better, isn’t that why you got into research?
<h2></h2>
&nbsp;

&nbsp;
