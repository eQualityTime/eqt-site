---
layout: post
title: "Open Voice Factory has updated"
permalink: "/2016/11/17/open-voice-factory-has-updated/"
date: "2016-11-17 10:13:17"
categories:
  - "azulejoe"
  - "eqt"
  - "internal"
---

Following some fairly intensive work by testers (thank you everbody!), we've updated the<a href="http://theopenvoicefactory.org/"> Open Voice Factory</a> as well as its <a href="http://communikate.equalitytime.co.uk/">CommuniKate</a> templates.

This has fixed one bug made one design change, and added one feature.

The bug was relatively simple - the colour wasn't been read from some PowerPoint cells correctly, which meant that they would take on the colour of whatever that cell had been on the previous page.

The feature was pretty simple as well, we added capital letters to the pagesets CommuniKate 12 and CommuniKate 20.

The design change was a little more involved.    Some AAC functions are a little more complex than others.  So while linking from a grid cell to another page is easy - making a cell clear the message window is a bit more difficult.

In the Open Voice Factory we get around this by using the hyperlink field that PowerPoint has for every object.  By putting special text inside that field, you could make the resulting communication app do just about anything (technically we are calling Javascript functions).

We used to have special commands that looked like this:

special::clear()

unhelpfully, it turned out that this format doesn't work with older version of PowerPoint, so we've completely rewritten the engine.  The up to date CommuniKate templates now have special commands that look like this:

ovf(clear())

These changes are now up on GitHub and live at <a href="http://theopenvoicefactory.org/">the Open Voice Factory website</a>.  They are also backward compatible - old designs that you have been testing will still work (although they will still show the colour bug, and they will only work on newer versions of PowerPoint).

Next on our todo list to to produce some instruction videos that go into the topic of special commands in more detail.
