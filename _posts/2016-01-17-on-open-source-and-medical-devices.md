---
layout: post
title: "On open source and medical devices..."
permalink: "/2016/01/17/on-open-source-and-medical-devices/"
date: "2016-01-17 10:27:38"
categories:
  - "communikate"
  - "disability"
---

<div>Although I’ve posted little about it, you’ll be aware that eQuality Time is a finalist in the Inclusive Technology Prize.  Nesta, who are running the prize provided funding and support for us to look at expanding the AzuleJoe software (and by extension, the CommuniKate page sets) into a fully sustainable open source AAC solution.</div>
<div></div>
<div>It’s a very interesting project, and it’s got a lot of potential to deliver help to people who aren’t in a position to make use of exciting AAC systems.</div>
<div></div>
<div>This post is slightly about AzuleJoe, and partly about something I’m turning over in my head about open source systems.</div>
<div></div>
<div>The alert reader will note that the AzuleJoe git repository is very clear:</div>
<div></div>
<div>
<h3><i>Disclaimer</i></h3>
<i>This software is designed to let healthcare professionals and interested individuals explore a pageset for use on an AAC device.</i>

<i>It is NOT an AAC device. AAC devices (including software released freely) must be registered as medical devices within the EU. A freely downloadable piece of AAC software must also comply with the relevant medical device legislation in any of the 100s of countries they it can be accessed in.</i>

</div>
<div><i> </i></div>
<div><i>We’re currently examining this process with a view to eventually registering, but this is a costly and time-consuming process, and we’d like to spend our time on development. Until then, AzuleJoe is for pageset demonstration, exploration, and research.</i></div>
<div><i> </i></div>
<div>There are two reasons for this,  the first one is sensible - AzuleJoe was first a small piece of code for demonstrating CommuniKate and it will be a while yet (although the Nesta deadline looms) before the released version is robust enough that I’d be comfortable with it being used as a full AAC device.</div>
<div></div>
<div>The second is legal. This is the <a href="https://www.gov.uk/government/publications/medical-devices-software-applications-apps/medical-device-stand-alone-software-including-apps">government position on medical devices</a>.</div>
<div></div>
<div>
<h3><i>Medical purpose</i></h3>
<i>Software that has a medical purpose could be a medical device. A medical device is defined in the Medical Device Directive (<abbr title="Medical Device Directive">MDD</abbr>) as software intended by the manufacturer to be used for the purpose of:</i>
<ul>
	<li><i>diagnosis, prevention, monitoring, treatment or alleviation of disease</i></li>
	<li><i>diagnosis, monitoring, treatment, alleviation of or compensation for an injury or handicap</i></li>
	<li><i>investigation, replacement or modification of the anatomy or of a physiological process</i></li>
	<li><i>control of conception</i></li>
</ul>
</div>
<div></div>
<div>(The relevant european directive is: <a href="http://eur-lex.europa.eu/LexUriServ/LexUriServ.do?uri=CONSLEG:1993L0042:20071011:en:PDF">93/42/EEC</a>)  Digging into it, there are places that explicitly include releasing software for free on the internet.</div>
<div></div>
<div>Very clearly all AAC devices are medical devices and are covered by the law, I have NO problem with this. I think that if there is a device that might be needed to say “Help, there’s a fire!” it’s pretty clear that it should be extremely robust.</div>
<div></div>
<div>On the other hand,  there’s a clear tension here… assistive technology is so incredibility individual (a topic, we’ve covered many many times) that it very naturally has people building things that would be incredibly inefficient.  The act, as written, seems to indicate that if I asked a, say, Etsy supplier of cushions for a specially designed one for a wheelchair because I knew</div>
<div></div>
<div>If I designed cushions on Etsy, and someone contacted me asking for a specially designed one for a wheelchair because the existing support caused me irritation, I suspect I’d probably say yes.  But  <a href="http://eur-lex.europa.eu/LexUriServ/LexUriServ.do?uri=CONSLEG:1993L0042:20071011:en:PDF">93/42/EEC</a>, as written suggests that the customer, if dissatisfied, could sue for the provision of an unregistered medical device.</div>
<div></div>
<div>As the world moves to move and more customisation of consumer goods: 3d printing of objects, custom designed clothes, print-on-demand books the medical device laws become harder and harder to enforce. More to the point,  as the world of disability moves from medical model to a co-design social model - classing assistive technology as a medical device looks less and less reasonable from a cultural perspective.</div>
<div></div>
<div>As it happens, I understand that registering a medical device of this type is relatively straight forward (it avoids diagnosis, monitoring or intrusive procedure) so we can fill out the paperwork, pay a fee, and then wait a few months (the solicitor we spoke to suggested nine months).    The issue for open source is that the world is bigger than just Europe.  To allow downloads from the US, we’d have to go though the US systems, but then there are 196 countries in the world and it’s the developing ones that have the most to gain from open source assistive technology.  The solicitor was very clear - to legitimately put out an open source AAC device we would have to do things:</div>
<div></div>
<ul>
	<li>be very clear that the software was only licence in the EU,</li>
	<li>actively block (presumably by ip filtering) users from other countries</li>
</ul>
<div></div>
<div>…and that seems to be Draconian and poorly thought out.</div>
<div></div>
<div>We’re going to spend some time thinking this thought and going back to the solicitors - both for our specific case and for the case of assistive technology in general.</div>
<div></div>
<div></div>
<div></div>
