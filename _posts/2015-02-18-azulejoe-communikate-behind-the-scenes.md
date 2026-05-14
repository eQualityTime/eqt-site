---
layout: post
title: "AzuleJoe: behind the scenes of the CommuniKate 20 demo"
permalink: "/2015/02/18/azulejoe-communikate-behind-the-scenes/"
date: "2015-02-18 10:00:34"
categories:
  - "azulejoe"
  - "code"
  - "communikate"
  - "disability"
---

One of the parts of CommuniKate 20 that turned out to be very popular is  <a href="/projects/azulejoe/">AzuleJoe, the demonstration software we use</a>.

It's time to talk a little bit about that live demo and how it works. This is one of those posts that's only focused on the technical reader. It will have very little value to the non-coders among you.

AzuleJoe is entirely open-source and, like almost all the code presented on this site, it's <a href="https://github.com/joereddington/azulejoe">available to download from github</a>.

When you view the live demo, what you are actually looking at is the CommuniKate 20 pageset running on the AzuleJoe software. The software that became AzuleJoe dates back to when I built a very small system for my little brother. When we started to prepare CommuniKate 20 for public release in 2014, the software was significantly overhauled into something that developed its own identity
<h3>The name ‘AzuleJoe’…</h3>
In case you are wondering,  'AzuleJoe'  is a Basque word meaning Tiles.  We were trying to find a word that sounds like it might be something to do with an AAC device and also includes “Joe” as the last three letters ("CommuniKate" rather painted me into a corner) so we were pretty happy with a short word that means Tiles.
<h3>Why is it separate?</h3>
Of course, we could have folded AzuleJoe in with CommuniKate and left it as a simple online demo. The reason we that we separated out the projects should be obvious to anyone browsing the repository: AzuleJoe can demonstrate any pageset, not just CommuniKate 20.   CommuniKate 20 is the <em>first </em>openly licensed pageset, we have no intention that it should be the <em>only. </em>

If you've got a pageset that you would like to see running online easily, then the AzuleJoe code will help out, and indeed, <i>Joe</i> will probably help out if you ask.
<h3>Design</h3>
<h3><strong><em>Edit - April 2016 - large amounts of the design section is now completely out of date and misleading. It remains here for historical interest only.</em> </strong></h3>
Some of AzuleJoe's design features might be a little unexpected on first viewing, but they are generally part of a reasoned view.  Let's look at one in particular.
<h4><strong>Full page images</strong></h4>
You might expect that the images that AzuleJoe works on to look like this:

<a href="http://joereddington.com/wp-content/uploads/2015/02/Screenshot-2015-02-13-12.10.12.png"><img class="aligncenter size-full wp-image-4896" src="http://joereddington.com/wp-content/uploads/2015/02/Screenshot-2015-02-13-12.10.12.png" alt="Screenshot 2015-02-13 12.10.12" width="195" height="172" /></a>

Instead they look like this:

<a href="http://joereddington.com/wp-content/uploads/2015/02/breakfast.jpg"><img class="aligncenter wp-image-4897" src="http://joereddington.com/wp-content/uploads/2015/02/breakfast-300x225.jpg" alt="breakfast" width="603" height="452" /></a>

There are sensible reasons for this. First of all it was useful for the development of the pageset. Kate put CommuniKate together as a PowerPoint file. I then exported that into images and put those images directly into the software. Each image has an accompanying JavaScript file that tells the software what do do when each zone on the screen is pressed. Currently I generate these JavaScript files by hand, but the next version of AzuleJoe should be able to generate them automatically from the PowerPoint files.

Here's the JavaScript file that goes with the image above.
<pre lang="JavaScript">function breakfast(){
reset();
    utterances[0][0]="yes ";
    utterances[1][0]=" ";
    utterances[2][0]=" ";
    utterances[3][0]="";
    utterances[4][0]="no";


    links[0][1]="1";
    utterances[1][1]="breakfast";
    utterances[2][1]="cereal";
    utterances[3][1]="porridge";
    utterances[4][1]="bran flakes";


    utterances[0][2]="toast";
    utterances[1][2]="butter";
    utterances[2][2]="croissant";
    utterances[3][2]="jam";
    utterances[4][2]="muesli";

    utterances[0][3]="boiled egg";
    utterances[1][3]="fried egg";
    utterances[2][3]="scrambled egg";
    utterances[3][3]="bagel";
    utterances[4][3]="full English";

    utterances[0][4]="beans";
    utterances[1][4]="fruit";
    utterances[2][4]="pancakes";
    utterances[3][4]="";
    utterances[4][4]="";

    document.main.src="images/breakfast.jpg";

}
</pre>
&nbsp;

You can see how simple this is to build, one image for every page and one very simple file to go with each one.

&nbsp;
<h5><strong>Why is this useful?</strong></h5>
We think that pageset design should be as simple as possible for users. If it's PowerPoint it can be a communication book as quickly as it can be a working AAC demo. We want to be able to say to people "Here is a PowerPoint Template, now you can build a pageset concentrating on the language rather than the buggy interface some programmer threw together. When you are finished. We'll expand it out for you."

&nbsp;
<h3>I like open source things, how can I get involved?</h3>
We love the idea of people helping out with the code. Because AzuleJoe is currently such a simple project, it's there are a lot of easy things that people can do to help. So if you'd like to fork the repo to, for example:
<ul>
	<li>provide <a href="http://en.wikipedia.org/wiki/Switch_access_scanning">scanning </a></li>
	<li>use native TTS on android (or any other format)</li>
	<li>retarget AzuleJoe to a different pageset</li>
	<li>import from (hard) or export to (medium) the <a href="http://www.openboardformat.org">openboardformat</a></li>
	<li>precompute utterances</li>
</ul>
Then we'd love to see what you can do.

&nbsp;

&nbsp;

&nbsp;

&nbsp;

&nbsp;

&nbsp;

&nbsp;

&nbsp;
