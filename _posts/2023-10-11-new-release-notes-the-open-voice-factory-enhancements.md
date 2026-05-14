---
layout: post
title: "New Release Notes: The Open Voice Factory Enhancements"
permalink: "/2023/10/11/new-release-notes-the-open-voice-factory-enhancements/"
date: "2023-10-11 10:41:04"
categories:
  - "uncategorized"
---

We're delighted to announce a bundle of updates to <strong>The Open Voice Factory</strong> that will enhance user experience and functionality, particularly in relation to feedback, error handling, and usability.
<h3>Notable Enhancements</h3>
<h5>1. Improved User Feedback and Logging</h5>
<ul>
 	<li>The most obvious change is the upload page now has a progress bar so you can see how much of your file has been uploaded.</li>
 	<li>Error messages have been rewritten to be more user-friendly and informative.</li>
 	<li>A bunch of extra checks so that users get a much more exact reason for any issues.</li>
 	<li>The whole system for giving feedback to the users has been rewritten and is now much more nicely laid out.</li>
 	<li>There are now warnings given if users upload a pageset that has unreachable pages in it (or two pages with the same name)</li>
</ul>
<h5>2. Robust Code</h5>
<ul>
 	<li>There's been a lot of refactoring and straightforward rewriting
<ul>
 	<li>The <em>create.sh</em> script is entirely rewritten as is <em>upload.php</em></li>
 	<li>The Pageset class NO longer stores the grid_size as it’s only relevant to the grids, simplifying the data model.</li>
 	<li>A host of small TODO items have been fixed to make the code more presentable and readable.</li>
</ul>
</li>
</ul>
<h5>3. Bugfixes</h5>
<ul>
 	<li>There was an issue where files that generated too many comments could cause a 414 error - that's been fixed.</li>
 	<li>Several bugs relating to setting up OVF on a new machine have been fixed.</li>
</ul>
<h3>What’s Next?</h3>
All these updates pave the way for more stable, reliable, and user-friendly experiences with The Open Voice Factory. We'll keep iterating and improving, and as always, your feedback is invaluable in this. Don’t hesitate to reach out with your thoughts, issues, or kudos!

Thank you for being with us on this journey, and we're excited to continue building and improving alongside our incredible user base.

Warm regards,

Joe Reddington and The Open Voice Factory Team.
