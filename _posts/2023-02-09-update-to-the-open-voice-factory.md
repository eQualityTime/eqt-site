---
layout: post
title: "Update to the Open Voice Factory"
permalink: "/2023/02/09/update-to-the-open-voice-factory/"
date: "2023-02-09 11:20:19"
categories:
  - "uncategorized"
---

<p><a href="https://theopenvoicefactory.org/">The Open Voice Factory</a> has had an update, the start of a few we have planned over the next few months. It should be invisible to users – it’s mostly been changes to the internals so that things work more efficiently.<br><br>Mildly worryingly  the above paragraph is directly copy-pasted from our last blog post about an update.  We promise we quite like the idea of new features, but it's also important to make sure the underlying software is as solid as possible. <br><br>The actual update is from <a href="https://github.com/eQualityTime/TheOpenVoiceFactory/commit/62cac7619848a945c0b76fa91aa283eaf5cf1aec">this commit</a>, to <a href="https://github.com/eQualityTime/TheOpenVoiceFactory/commit/f42c8edc438d05db5de68f4f46d6e77d10ac698e">this commit</a>.  It includes: </p>



<ul>
<li>The introduction of test cases for php</li>



<li>The improvement of the python regression test reporting - the code now tells you all the files that failed comparission (rather than the just the first) and prints out the commands to compare them with diff tools.  </li>



<li>Refactoring out a persistent but untimately unecessary dependency that was wrapped right around the main code. 
<ul>
<li>As a result, the uncovering of a minor bug that affected our Arabic pageset. </li>
</ul>
</li>



<li>Begining to improve the 'success' page that you see when you create an aid. Much more to do there. </li>
</ul>



<p></p>



<p>The next major things on our roadmap are to completely revamp the 'success' (and indeed 'failure') pages that you see after a pageset has been uploaded.  Then, it's working on Google Ads to drive a little more traffic our way. </p>
