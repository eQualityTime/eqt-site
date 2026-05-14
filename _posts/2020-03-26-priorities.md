---
layout: post
title: "Priorities"
permalink: "/2020/03/26/priorities/"
date: "2020-03-26 07:43:25"
categories:
  - "uncategorized"
---

For the next few months eQuality Time is going to be focusing it's efforts on a complete rewrite of the code for the Open Voice Factory, as well as experimenting with creating virtual White Water Writer camps.

There's a lot of reasons for the rewrite:
<ul>
	<li>The old github repo is extremely large because it contains quite a lot of versioned PowerPoint files and other 'stuff' - we want a much smaller repo for people to check out and play with</li>
	<li>The current architecture forces us to use a particular layout of input grids - we want something much smoother and more extendable</li>
	<li>OVF is written in Python 2.7, a language that <a href="https://en.wikipedia.org/wiki/History_of_Python#Version_3" rel="nofollow">ended full support this year</a> - it's time to be working in python 3.</li>
	<li>There are bugs - there are sneaking and horrible bugs lurking around and by the time we fish them all out we made as well have rewritten the whole codebase.</li>
	<li>We want to release a new version of CommuniKate, which is ready to go, but we want to add some features to both the templates and the codebase at the same time - and it's better to do it all at once.</li>
</ul>
You can keep up with the rewrite here: <a href="https://github.com/eQualityTime/Public/issues/111">https://github.com/eQualityTime/Public/issues/111</a>
