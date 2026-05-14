---
layout: post
title: "Open source Medical Device Registration"
permalink: "/2018/06/04/open-source-medical-device-registration/"
date: "2018-06-04 16:33:06"
categories:
  - "uncategorized"
---

Several years ago, at the start of the Open Voice Factory project, it became clear that we'd need to register the Open Voice Factory, or some part of it, as a medical device. It was publicised to, <a href="https://www.nice.org.uk/Media/Default/About/what-we-do/NICE-guidance/NICE-medical-technologies/Medical-technology-definition.pdf">in the words of the relevant european directive 'mitigate handicap'</a>, and so it needed to be registered. There is NO moral way around that.

It also became clear that there were almost NO other open source medical devices. Or at least, none that could be found. The only documentation was largely incomprehensible and everything was guarded. Nobody had put their technical file online, almost nobody wanted to say what their technical file contained.

I swore that by the end of the process I'd write the document I wanted at the start.

It will be a while before I can write that post, but I promise that I'll put everything relevent here in the meantime.

Currently, that's relatively little (well, it's 6,000 words, but most of the good content is at the bottom). But I try and give you most of the information I have.

As a result of the Nesta Prize we had £10,000 in fees we could give to consultant to help us through this process. We wanted to do everything right, and so we got professionals in. I've reproduced the majority of the correspondence (or at least everything that might be useful to another project like ours) below. It's all entirely focused on our situation and, as written below, nobody takes any responsibility for the advice within.

In the coming months I hope to be adding our technical file to this post, as well as doing updates to the correspondence, and some content from the people helping us make the technical file.
<h1>Resources</h1>
This is the letter we sent to the MRHA originally:  <a href="/wp-content/uploads/2018/06/MRHA-letter.pdf" rel="">MRHA letter</a>.
<h6>04/06/18 17:12:</h6>
Here's were we are at the moment. We've consulted with a developer who has experience taking software through medical device registration and who already has some familiarity with our work.  Here's the understanding we now have:

To register as a medical device you must produce a technical file. Part of that technical file is about the organisation itself - how do you decide what features to add, how do you assess risk and so on.  To show this, we need to have a set of policies that cover the developement of the device, and, we need to be able to show that we are following them.  So the process looks like this:
<ul>
	<li>Write and approve policies</li>
	<li>Wait (while writing the rest of the technical file)</li>
	<li>Check that we've been following our own policies (with evidence)</li>
	<li>Add the evidence to the technical file and submitt.</li>
</ul>
Our consulting developer has recommended the following five policies (based on his experience, this isn't a standard set):
<ul>
	<li>Development,</li>
	<li>Document Management,</li>
	<li>Risk Management,</li>
	<li>Continuous Improvement</li>
	<li>Post Market Surveillance</li>
</ul>
Now, the medical device rules say that you have to have a 'state of the art' process.  It appears that you can either prove your own process to be state of the art, or follow one of the International Standards, on the basis that it's understand that these standards establish the state of the art.  The relevent standards here appear to be:
<ul>
	<li>IEC 82304, 6</li>
	<li>ICE 2304</li>
	<li>ISO 14971</li>
	<li>Possibly  ISO 13485</li>
</ul>
The standards aren't publically availible, in fact they are expensive to purchase, which is one of the other barriers to Open Source Projects getting medical device status.    In any case they have statements like "There should be a throught process for X", whereas the policies say "Our process for X is" so there should be some flexbility.

We've tracked the process of producing these policies in <a href="https://github.com/eQualityTime/Public/issues/7">this github issue</a>.

<strong>30/07/18 17:12:</strong>

Okay, the policies have been produced, we've been implementing them happily, and we're now at the point of creating a technical file, which in summary is "The policies and the evidence that we are following them" but which actually contains a few more bits. Our ongoing issue for this is: <a href="https://github.com/eQualityTime/TheOpenVoiceFactory/issues/73">https://github.com/eQualityTime/TheOpenVoiceFactory/issues/73</a>

&nbsp;
<h1>Communications</h1>
It started with:
<h2>Jul 11, 2016, 3:44 PM</h2>
The first of the emails
<div id="m_-1062097422982579062bloop_customfont"><em>Hi Colin, </em></div>
<div id="m_-1062097422982579062bloop_customfont"></div>
<div id="m_-1062097422982579062bloop_customfont"><em>Great to speak to you on the phone last week.  I’ve included some information. </em></div>
<div id="m_-1062097422982579062bloop_customfont"></div>
<div id="m_-1062097422982579062bloop_customfont"><em>This is azuleJoe: <a href="/projects/azulejoe/" target="_blank" data-saferedirecturl="https://www.google.com/url?q=/projects/azulejoe/&source=gmail&ust=1526746380065000&usg=AFQjCNFoq23tb07kZprgJ5OAK0IRh1idlw" rel="noopener">http://equalitytime.<wbr />co.uk/projects/azulejoe/</a></em></div>
<div id="m_-1062097422982579062bloop_customfont"><em>This is a handy video showing it working: <a href="/5711/2016/03/28/azulejoe-development-snapshot/" target="_blank" data-saferedirecturl="https://www.google.com/url?q=/5711/2016/03/28/azulejoe-development-snapshot/&source=gmail&ust=1526746380066000&usg=AFQjCNHau_Kf4hJ0Hpp31gvv8wUmu9CysQ" rel="noopener">http://equalitytime.<wbr />co.uk/5711/2016/03/28/<wbr />azulejoe-development-snapshot/</a></em></div>
<div id="m_-1062097422982579062bloop_customfont"></div>
<div id="m_-1062097422982579062bloop_customfont"><em>Here are two other software systems that do the same thing, but are paid for: <a href="https://thinksmartbox.com/product/the-grid-2/" target="_blank" data-saferedirecturl="https://www.google.com/url?q=https://thinksmartbox.com/product/the-grid-2/&source=gmail&ust=1526746380066000&usg=AFQjCNEHKnYonTcOR14nGCQfUq2adzs_vQ" rel="noopener">https://thinksmartbox.<wbr /><span class="il">com</span>/product/the-grid-2/</a>  and <a href="http://www.assistiveware.com/product/proloquo2go" target="_blank" data-saferedirecturl="https://www.google.com/url?q=http://www.assistiveware.com/product/proloquo2go&source=gmail&ust=1526746380066000&usg=AFQjCNE-cH0vcEwIUrCg2w06DUSrzlpxJg" rel="noopener">http://www.assistiveware.<wbr /><span class="il">com</span>/product/proloquo2go</a> .  (There are a wide range of other manufacturers - but they produce the hardware as well as the software, so I suspect that would be difficult to untangle).</em></div>
<div id="m_-1062097422982579062bloop_customfont"></div>
<div id="m_-1062097422982579062bloop_customfont"><em>What’s the next step? </em></div>
&nbsp;
<div id="m_-1062097422982579062bloop_sign_1468248009071315968" class="m_-1062097422982579062bloop_sign"></div>
<h2 class="m_-1062097422982579062bloop_sign">Sep 20, 2016</h2>
<div class="m_-1062097422982579062bloop_sign">(I had sent several follow ups)</div>
<div class="m_-1062097422982579062bloop_sign"></div>
<div class="m_-1062097422982579062bloop_sign">
<div><em>Hi Joe</em></div>
<div></div>
<div><em>Sorry for the delay in getting back to you and thanks for the follow up. I’ve reached out to a member of our consulting team to get their feedback as to whether or not your technology is likely to be considered a medical device in the EU. I’ll be back in touch as soon as I have their feedback.</em></div>
<div></div>
<div><em>KR</em></div>
<div></div>
<div><em>Colin</em></div>
</div>
<div></div>
<div>followed by:</div>
<div></div>
<div>

<em>Hi Joe</em>

<em>I’ve just received the following feedback from our software consultant. I asked him if he thought your technology would be regulated as a device. He noted:</em>

<em>'Possibly – from the MDD :  “compensation for a handicap” .  Neither of the 2 competitors below mention anything about regulation / consideration as a medical device !</em>

<em>From MEDDEV 2.1/6 – if the software only communicates data, then it is not covered by MDD.</em>

<em><u>There are 2 questions: is enabling speech is a medical benefit to the patient ?; does the device do more than communicate data ?</u></em>

<em>I think it would be worth asking MHRA'</em>

<em>If you could provide feedback on the two underlined questions we can consider further.</em>

<em>Kind regards</em>

<em>Colin</em>

</div>
<div></div>
<h2>Thu, Sep 22, 2016, 3:12 PM</h2>
<div>

<em>Interesting.  </em>
<div></div>
<div><em>Very much depends on the definitions.   So enabling speech doesn't change anything from a medical point of view - (except in the sense that you can tell your doctor that you are feeling faint, or having stomach pains), it's all about social interaction enpowerment and so on.  Obviously there is a knock on effect on mental health, but I'm assuming that isn't what is being asked. </em></div>
<div></div>
<div><em>For the second question: </em></div>
<div><em>Depends what you mean by data - the device *could* track usage information and record data in that sense. but in real terms - NO really.  Certainly if there is a hardish or fastish rule then we could design around it... </em></div>
<div></div>
<div><em>Does that make sense? </em></div>
<div></div>
<div><em>For your interest - here's a video of the tech in use... <a href="https://www.youtube.com/watch?v=CZQc1yGMYvM" target="_blank" data-saferedirecturl="https://www.google.com/url?q=https://www.youtube.com/watch?v%3DCZQc1yGMYvM&source=gmail&ust=1526746379207000&usg=AFQjCNFiPULtz-gXOwTy-TUjAjQvwsryyw" rel="noopener">https://www.youtube.<span class="il">com</span>/watch?v=CZQc1yGMYvM</a></em></div>
</div>
<div></div>
<h2>Tue, Oct 4, 2016, 8:44 AM</h2>
<div><em>Joe</em></div>
<div>
<div></div>
<div><em>Given the borderline nature of your technology I think we would recommend sending an email/letter to the MHRA to ask for their opinion on the classification. Just in case you don’t know the MHRA are the UK Competent Authority <a href="https://www.gov.uk/government/organisations/medicines-and-healthcare-products-regulatory-agency/services-information" target="_blank" data-saferedirecturl="https://www.google.com/url?q=https://www.gov.uk/government/organisations/medicines-and-healthcare-products-regulatory-agency/services-information&source=gmail&ust=1526746379176000&usg=AFQjCNG69vrG2pHBTb0N5AhrtHWN90eZgw" rel="noopener">https://www.gov.uk/government/organisations/medicines-and-healthcare-products-regulatory-agency/services-information</a></em></div>
<div></div>
<div><em>We can help draft the correspondence but its always better if it comes from the manufacturer. I’d estimate it would take no more than 4-5 hours work (at £150ph) to prepare the correspondence on your behalf if you’d like to proceed this way.</em></div>
<div></div>
<div><em>Kind regards</em></div>
<div></div>
<div><em>Colin</em></div>
</div>
<div></div>
<h2>Tue, Oct 4, 2016, 11:31 AM</h2>
<div></div>
<div>
<div id="m_-2765789486644705684bloop_customfont">Let’s do it.  What’s the next thing you need from us?</div>
<div id="m_-2765789486644705684bloop_customfont"></div>
<div id="m_-2765789486644705684bloop_customfont">J</div>
</div>
<div></div>
<h2>Fri, Oct 7, 2016, 12:20 PM</h2>
<div>
<div><em>Hi Joe</em></div>
<div><em>Here is the short proposal and agreement. If you’d like to proceed could I ask that you sign and return both?</em></div>
<div><em>Kind regards</em></div>
<div><em>Colin</em></div>
</div>
<div></div>
<h2>Wed, Oct 12, 2016, 4:59 PM</h2>
<div></div>
<div></div>
<div><em>Signed and attached :) </em></div>
<div><em>J</em></div>
<div></div>
<h2>Mon, Oct 17, 2016, 4:43 PM</h2>
<div>(Some emails removed because I hadn't filled out the form properly...)</div>
<div></div>
<div>
<div><em>Thanks Joe. Our project management team will be in touch shortly to introduce the consultant who will pick up the work.</em></div>
<div><em>Kind regards</em></div>
<div><em>Colin</em></div>
</div>
<div></div>
<h2>Oct 18, 2016, 2:42 PM</h2>
<em>Dear Mr. Reddington,</em>

<em> I hope all is well. My name is Patrice and I am part of Emergo’s project management team coordinating your <strong>Device Classification project</strong>. I would like to thank you for entrusting Emergo with this project. My primary job function is to ensure that all project related work progresses successfully, so please feel free to contact me if you ever have any concerns regarding your account. Below I would like to discuss some project details with you. </em>

<em> </em>

<em><strong><u>Scope
</u></strong>As per the proposal the scope is currently defined as follows:</em>

<em>Emergo provides support with device classification for AzuleJoe (5 budgeted hours). </em>
<ol>
	<li><em>E-Quality Time Limited wants to determine if the technology would be classified as a Medical Device under the Medical Device Directive (MDD).</em></li>
	<li><em>Emergo will prepare a document to be sent to the UK Competent Authority (MHRA) to ask for their determination of the classification.</em></li>
	<li><em>It is recommended that E-Quality Time Limited send the final document to MHRA as this, in our opinion, solicits a better response.</em></li>
</ol>
&lt;some information removed as it pertains only to Emergo's internal workings&gt;

&nbsp;
<h2>Wed, Oct 19, 2016, 9:19 PM</h2>
Hello Joe,

I have the links and information provided to Colin in September.

I assume I should prepare the MHRA enquiry from the perspective of AzuleJoe *<strong>not</strong>* being a medical device ?

Kind regards

Brian
<h2>Thu, Oct 20, 2016, 3:46 PM</h2>
<div id="m_-7299920457255669486bloop_customfont">Hi Brian,</div>
<div id="m_-7299920457255669486bloop_customfont"></div>
<div id="m_-7299920457255669486bloop_customfont">That would be nice for us,  but the most important thing is that the decision is correctly made and gives some cover for any future developers doing the same thing.  :)</div>
<div id="m_-7299920457255669486bloop_customfont"></div>
<div id="m_-7299920457255669486bloop_customfont">J</div>
<div></div>
<h2>Thu, Oct 20, 2016, 3:57 PM</h2>
<div>

Thanks Joe – I will reason the classification using the MHRA guidelines, so that the view we present is clear – and hopefully the MHRA will agree – but point out flaws if necessary.

Regards

Brian

</div>
<h2>Sun, Oct 23, 2016, 9:06 PM</h2>
Hi Joe,

I’ve worked through the MHRA guidance again – please see my discussion doc attached, and the MHRA guidance.

The key question is on the medical definition of what azuleJoe does for a user – if the phrase “Compensation for a handicap” is appropriate for enabling speech, then the device is considered a medical device !

Based on this assumption, it would be class I, which is a low regulatory burden.

Please review and comment ?  if a call would be a good idea, please suggest a time on Tuesday ?

Kind regards

Brian
<h2>Tue, Oct 25, 2016, 1:34 PM</h2>
<div id="m_-2389123040399684174bloop_customfont"><em>Hi Brian, </em></div>
<div id="m_-2389123040399684174bloop_customfont"></div>
<div id="m_-2389123040399684174bloop_customfont"><em>One minor thing - although most accesses will be by tablet-  the Open Voice Factory itself is a website.  </em></div>
<div id="m_-2389123040399684174bloop_customfont"></div>
<div id="m_-2389123040399684174bloop_customfont"><em>Any time good for a call in the afternoons.  My mobile is 07703683028. </em></div>
<div id="m_-2389123040399684174bloop_customfont"></div>
<div id="m_-2389123040399684174bloop_customfont"><em>J</em></div>
<div></div>
<h2>Fri, Oct 28, 2016, 9:29 AM</h2>
<div></div>
<div>

<em>Dear Joe,</em>

<em>Please find attached the letter for the MHRA.</em>

<em>I suggest you could send to X  – who has responded to prior requests about software.</em>

<em>Kind regards,</em>

<em>Brian</em>

</div>
<div></div>
<div></div>
<div>(some hangling on the langage of the letter, the version I sent was this one: <a href="/wp-content/uploads/2018/05/MRHA-letter-bg.doc" rel="">MRHA letter</a>).</div>
<div></div>
<h2>Mon, Nov 7, 2016, 1:25 PM</h2>
<div>

<em>Hi Brian, </em>
<div></div>
<div><em>Just wanted to check in on a few things while we wait for a reply from the MHRA, </em></div>
<div></div>
<div><em>I've got some funders to report back to - and they are interested in timescales - I know this is a movable feast, but in your experience, could you tell me what a 'fast' and 'slow' timescale might look like? </em></div>
<div></div>
<div><em>The other thing I wanted to give a small head's up on - we're an open project and thus need to make sure that we are communicating what we do widely, I'm assuming quoting emails from you guys  and so on is all fine - if there is any issue with that do let me know. </em></div>
<div></div>
<div><em>Joe</em></div>
</div>
<div></div>
<div></div>
<h2>Mon, Nov 7, 2016, 2:50 PM</h2>
<div></div>
<div>

<em>Hi Joe,</em>

<em>Timescales on response from the MHRA should be in less than 4 weeks – but no knowing !</em>

<em>After that – if CE mark is required, it can be done fairly quickly – your technical team would do most of the work, but the technical file could be assembled in 2 or 3 months.</em>

<em>In terms of quoting – it might be best to check what you want to quote – we issue disclaimers that information provided is solely for the particular customer, and information for you may not be applicable to a wider audience.  In the regulatory space, it’s seldom a case of “one size fits all” !</em>

<em>Regards</em>

<em>Brian</em>

</div>
<div>(consider yourselves disclaimed)</div>
<div></div>
<h2>Thu, Nov 10, 2016, 3:27 PM</h2>
<div>

Hi Brian,
<div></div>
<div>It was in the contact of quoting email conversations when writing up the process of licensing ourselves as a medical device for our blog.  Does that make sense?</div>
<div></div>
<div> J</div>
</div>
<div></div>
<h2>Thu, Nov 10, 2016, 7:33 PM</h2>
<div></div>
<div>

<em>Hi Joe,</em>

<em>Yes – and I think that would be fine if you acknowledge Emergo as the source.</em>

<em>Regards</em>

<em>Brian</em>

</div>
(included only because you're reading that very blog)

&nbsp;

&nbsp;
<h2>Thu, Feb 2, 2017, 1:21 PM</h2>
<em>Hi Brian, </em>

<em>MHRA have come back to us with:</em>

<em>"Dear Joe,</em>

<em>Firstly I must apologise for the lengthy delay in replying to your enquiry due to unforeseen staffing issues.</em>

<em>With regard to your letter we would tend to agree with your opinion that the product is likely to be a Class I medical device under Rule 12.</em>

<em>Regards.</em>

<em>Rob Higgins</em>

<em>"</em>

<em>What's the next step? </em>
<h2>Thu, Feb 2, 2017, 1:40 PM</h2>
<em>Hi Joe,</em>

<em>This is a typical MHRA response – they don’t give a strong opinion !  This is perhaps a borderline decision, and the only way to get a firm opinion would be through the courts.</em>

<em>The next step would be to build up a technical file, on the basis of which you can sign a declaration of conformity and apply the CE mark to the product.  </em>

<em>If you’d like Emergo’s assistance in this process, I can request a proposal be sent to you .</em>

<em>Kind regards</em>

<em>Brian</em>

&nbsp;
<h2>Thu, Feb 2, 2017, 1:48 PM</h2>
That's interesting - when you say technical file - what would that look like?
<div>J</div>
<div></div>
<h2>Thu, Feb 2, 2017, 3:06 PM</h2>
<div>

Hi Joe,

A technical file is a summary of the product – how it works, and for a product like this will be about 20 documents, written to comply with 3 standards – risk management, software life cycle development and usability. A few of the documents address regulatory requirements.

Kind regards

Brian

</div>
<h2>Tue, Feb 7, 2017, 12:40 PM</h2>
Cool,  do you have an example laying around somewhere can we could use to get our heads in the right place for moving on? We also need to start talking about US regulation as well.
<div>J</div>
&nbsp;
<h2>Wed, Feb 8, 2017, 9:16 AM</h2>
Hi Joe,

There is no “one size fits all” – but below is a typical list of documents you would expect to see in such a tech file:
User Requirement Specification
Software Development Plan
Risk Management Plan
Risk Analysis Report
Software Requirement Specification
Verification Test Plan and Specification
Verification Test Results
Validation Test Plan and Specification
Validation Test Results
Trace Matrix
Risk_Management_Report
Usability Engineering Plan
Release note
Labelling note
Essential Requirements Checklist
Declaration of Conformity
Technical File Table of Contents
Clinical Evaluation Report
Usability Engineering Report
Release Design Review

Kind regards
Brian
<h2>Wed, Feb 8, 2017, 12:19 PM</h2>
Cool. We'll get started - what's our next move in terms of the US?
<div>J</div>
<div></div>
<h2>Wed, Feb 8, 2017, 12:29 PM</h2>
<div></div>
<div>

Hi Joe,

We need to identify a predicate device – a similar device already in use in the USA – can you suggest one/more ?

With this info, I can check to advise what will be required.

Kind regards

Brian
<h2>Wed, Feb 8, 2017, 12:42 PM</h2>
</div>
Hi Brian.
<div>The single most obvious example are  prologue2go (as an app)  (<a href="https://itunes.apple.com/gb/app/proloquo2go-symbol-based-aac/id308368164?mt=8" target="_blank" data-saferedirecturl="https://www.google.com/url?q=https://itunes.apple.com/gb/app/proloquo2go-symbol-based-aac/id308368164?mt%3D8&source=gmail&ust=1526749264249000&usg=AFQjCNGrwq_8AaicifVpy6KtQZyeNX5AAQ" rel="noopener">https://itunes.apple.<span class="il">com</span>/gb/<wbr />app/proloquo2go-symbol-based-<wbr />aac/id308368164?mt=8</a>) and CoughDrop (<a href="https://www.mycoughdrop.com/" target="_blank" data-saferedirecturl="https://www.google.com/url?q=https://www.mycoughdrop.com&source=gmail&ust=1526749264249000&usg=AFQjCNFcxW8o2V_U_skbtpy3q15HsmbBNg" rel="noopener">https://www.mycoughdrop.<span class="il">com</span></a>) as a website. Sound good?</div>
<div></div>
<div>J</div>
<h2>Thu, Feb 9, 2017, 11:59 AM</h2>
<div>

Hi Joe,

I’ve searched the FDA databases – and not found anything related to speech or speaking assistance. This leads me to assume that such a device would be 510k exempt or un classified – and the only way to confirm this would be to submit a 513g to the FDA which is a request to confirm classification, which is difficult here as we don’t have one !

Neither of the 2 you listed below show up !  so I suggest that we submit an RFD to the FDA <a href="http://www.fda.gov/RegulatoryInformation/Guidances/ucm126053.htm#IID" data-saferedirecturl="https://www.google.com/url?q=http://www.fda.gov/RegulatoryInformation/Guidances/ucm126053.htm%23IID&source=gmail&ust=1526749297324000&usg=AFQjCNHp-il0TQVVlA9nRfOr5WbsXpsdiA">http://www.fda.gov/RegulatoryInformation/Guidances/ucm126053.htm#IID</a>

There are still some hours in this project, and I could draft and send such an RFD in an hour or so – let me know if I should proceed.

Kind regards

Brian

</div>
<h2>Thu, Feb 9, 2017, 12:29 PM</h2>
<div>

That would match our understanding.   Please do :)
<div></div>
<div>J</div>
</div>
<div></div>
<h2>Fri, Feb 10, 2017, 7:06 AM</h2>
<em>Hi Joe,</em>

<em>Emergo colleagues advised that an RFD is for a combination device, and a better option would be an email – which I’ve sent off – see below…  we should get an answer in a few days…</em>

<em>Kind regards</em>

<em>Brian</em>

-----

Dear sir/madam,

We are assisting a company (in the UK) that has developed a speech aid for those who are unable to speak. The device is software, running on a tablet or similar computing platform.

The user indicates what they want to say by selecting icons on a touch screen, then the software builds a phrase or sentence which is digitally generated and played through a loudspeaker for others to hear.

The device may be viewed here:  <a href="http://www.theopenvoicefactory.org/" data-saferedirecturl="https://www.google.com/url?q=http://www.theopenvoicefactory.org/&source=gmail&ust=1526749382858000&usg=AFQjCNGUYnk4Tqf6uXQMdRYZQTu_VtMelw">http://www.theopenvoicefactory.org/</a>

The device is considered a medical device in some countries, and the company would like to know if this device is considered a medical device by the FDA, and if so, a classification for the device. We have searched the FDA classification database, under the Ear, Nose, Throat panel, but not found any suitable product code.

We would appreciate your assistance,

Kind regards,

Brian

&nbsp;
<h2>Tue, Apr 25, 2017, 9:29 AM</h2>
I've removed a bit of haggling where I was asking for a summary that I could give to funders.  We ended up with this, which I've included as a fair summary.

Joe

<em>Hi Joe,</em>

&nbsp;

<em>Ok – my text can be as follows:</em>

&nbsp;

<em>CE Marking</em>

<em>The MHRA have confirmed that the device can be classified as a Class I medical device. CE marking for a Class I medical device is a self-declaration, based on a technical file against which a declaration of conformity can be signed by the manufacturer.</em>

<em>FDA clearance</em>

<em>It is not clear whether the product requires clearance from the FDA. Accordingly, we have submitted an enquiry to the FDA seeking clarification. The standard FDA response has been that “this evaluation process may take 60 or more days”. Other than a request for an update, we are not able to advance the FDA clearance process at this stage.</em>

<em>If this text is sufficient, I can apply to a letterhead. It will need to go through a peer review process within Emergo, which may take a day or two.</em>

<em>Kind Regards</em>

<em>Brian</em>
<h2>Mon, Jun 12, 2017, 3:22 PM</h2>
<div>

<em>Hi Brian, </em>
<div></div>
<div><em>I've been reviewing the project here and I wondered if you could help us out by answering a couple of questions? Some are for internal use, but most are so that we can answer questions that we are getting: </em></div>
<div></div>
<div>
<ul>
	<li><em>What is the penalty (other than being sued if it goes wrong) for failing to register a device.</em></li>
	<li><em>What happens when we change the code (as in, fix a bug or add a feature)? Do we have to re-register?</em></li>
	<li><em>Does porting an app to a new piece of software need another registration process (i.e. do we have to do this seperately for iPhone and Android devices)?</em></li>
	<li><em>Are there any examples of tech files anywhere?</em></li>
	<li><em>Is there an open list of other devices that are registered as medical devices? How much information do companies/regulators have to publish on the topic?</em></li>
</ul>
<div><em><span style="color: #24292e; font-family: -apple-system, system-ui, 'Segoe UI', Helvetica, Arial, sans-serif, 'Apple Color Emoji', 'Segoe UI Emoji', 'Segoe UI Symbol';">Joe</span></em></div>
</div>
</div>
<div></div>
<h2>Mon, Jun 12, 2017, 7:51 PM</h2>
<div>

<em>Hi Joe,</em>

<em>See responses below…</em>

<em>Kind regards</em>

<em>&lt;snip&gt;</em>

&nbsp;

</div>
<div>
<ul>
	<li><em>What is the penalty (other than being sued if it goes wrong) for failing to register a device. – I don’t know – would need to check with MHRA / lawyer</em></li>
	<li><em>What happens when we change the code (as in, fix a bug or add a feature)? Do we have to re-register?  No – just sign a new DoC for major revisions</em></li>
	<li><em>Does porting an app to a new piece of software need another registration process (i.e. do we have to do this seperately for iPhone and Android devices)?  - only if intended use or mode of operation changes. You can define the product as multi-platform</em></li>
	<li><em>Are there any examples of tech files anywhere? Not sure – but there is a guidance - attached</em></li>
	<li><em>Is there an open list of other devices that are registered as medical devices? How much information do companies/regulators have to publish on the topic?  Not much !  MHRA has a listing of class I devices, but there is no detail other than company name</em></li>
</ul>
<em>&lt;snip&gt;</em>

</div>
&nbsp;

&nbsp;
<h2>Fri, Jul 7, 2017, 10:38 AM</h2>
Good afternoon Joe,

I hope you are well.  I am emailing with a quick project update.

Brian last checked in with the FDA in May, but we have still not received a response.  They did indicate that it could take 60 days or more, but we are uncertain when or if they will reply.  How would you like to proceed?  Would you like us to send another reminder?  Please advise.

<em>Project hours: 3.75 hours worked (1.25 hours remain).</em>

Thank you!

Regards,

Patrice
<h2>Fri, Jul 7, 2017, 12:48 PM</h2>
HI Patrice,
<div>Yes, please do :)</div>
<div></div>
<div> J</div>
<div></div>
<div></div>
<div></div>
<h2>Fri, Jan 19, 2:51 PM, 2018</h2>
<div>

Good afternoon Joe,

I hope all is well. I am emailing to inform you we did not receive any response to our follow up with both the Device Determination distribution group DeviceDetermination@fda.hhs.gov or DICE@fda.hhs.gov (only an automated response). We had also reached out internally to another colleague in the US (who suggested DICE) and she commented that it is unfortunate they did not respond and they have had more than enough time to do so. I have noted that this has also occurred in at least 2 other projects where we sent emails for feedback and I am not certain what the reason for their unresponsiveness may be.

At this time, I wanted to check in to see if you would like any further assistance under this proposal (161007-57210)? Or how would you like to proceed? There are still 1.25 hours remaining.

Thank you!

Regards,
Patrice

</div>
<div></div>
<h2>Tue, Jan 23, 2018 5:32 PM</h2>
<div>To clarify - is that 'of the three projects we have doing this, none have received a reply' or 'of the 30 projects we have doing this, three haven't received one' ?</div>
<div></div>
<div></div>
<h2>Wed, Feb 14, 2018 11:24 AM</h2>
<div>

Good afternoon Joe,

I hope you are well.  My apologies for the delayed response.  We have not tracked this for all offices, so I meant in my experience we had this happen a few times (so probably more along the lines of 3/30 although this would be a guesstimate as I do not have numbers for informal FDA email inquiries sent by other offices/Project Managers).

However, as I mentioned, we still have a bit of consulting time left so we would be happy to continue to try to outreach to the FDA to try to push for a response.  Please let us know how you would like to proceed.

</div>
<h2>Mon, Feb 26, 8:31 PM</h2>
Please do.
<div>One other thing: I have to provide a, I think, 'tech file' to the UK medical device people but I have NO idea where to start making one.  Do you have an examples or case studies laying around that might provide a starting point for us?</div>
<div></div>
<div>Joe</div>
<div></div>
<h2>Tue, Feb 27, 1:18 PM</h2>
Good afternoon Joe,

Thank you for your reply.  I will let Brian know to try another outreach to the FDA.

Regarding your other inquiry, I will put you in touch with my colleague in Business Development, Mr. Rehema Mussanzi (in copy), who can assist with providing information on Technical Files and what Emergo can offer to support.

We also have a resource library on our website with some free information to get you started.  For example a white paper on <a href="https://www.emergogroup.com/resources/articles/white-paper-technical-file-ce-marking" data-saferedirecturl="https://www.google.com/url?q=https://www.emergogroup.com/resources/articles/white-paper-technical-file-ce-marking&source=gmail&ust=1528214476099000&usg=AFQjCNGaVumueXutyWSSrHigWqCDjOlwuQ">Preparing a European CE Technical file for a Medical Device</a> or a video on <a href="https://www.emergogroup.com/resources/videos-ce-mark-approval-process-europe" data-saferedirecturl="https://www.google.com/url?q=https://www.emergogroup.com/resources/videos-ce-mark-approval-process-europe&source=gmail&ust=1528214476099000&usg=AFQjCNHi7Ydf6ujlXQD4ky3g_MKTucxFyA">In-Depth: Europe CE Marking Medical Device Approval and Compliance</a> with a brief segment on preparing a Technical File.

&nbsp;
<h2>Wed, Feb 28, 6:13 PM</h2>
Awesome, will look forward to hearing form Rehema

Joe
<h2>Mon, Mar 5, 7:38 PM</h2>
Hello Joseph,

Thanks for requesting the whitepaper about European Tech Files. Please click this link to download (PDF):
<a class="m_-558145864096570210_blank" href="http://www2.emergogroup.com/e/10582/ech-file-whitepaper-emergo-pdf/52vdqc/750991032" target="_blank" data-saferedirecturl="https://www.google.com/url?q=http://www2.emergogroup.com/e/10582/ech-file-whitepaper-emergo-pdf/52vdqc/750991032&source=gmail&ust=1528214475282000&usg=AFQjCNEBLpyFma1f6S11zYoAugKcItIRMg" rel="noopener">Download</a>

For additional information about Europe, check out our Library: <a href="http://www2.emergogroup.com/e/10582/resources-europe/5jsrgj/750991032" target="_blank" data-saferedirecturl="https://www.google.com/url?q=http://www2.emergogroup.com/e/10582/resources-europe/5jsrgj/750991032&source=gmail&ust=1528214475282000&usg=AFQjCNHwXjlQ6tot9bS0L_d-YoNimKi7NA" rel="noopener">www.emergogroup.com/resources/<wbr />europe</a>

Regards,
<strong>Rehema</strong>

&nbsp;
<h2>Monday, 23 April 2018 3:56 PM</h2>
<em>(first ever response from the FDA - sent to Emergo rather than eQuality Time)</em>

Dear Brian Goemans,

Thank you for contacting the Division of Industry and Consumer Education (DICE) at FDA's Center for Devices and Radiological Health (CDRH) <a href="mailto:DICE@fda.hhs.gov">DICE@fda.hhs.gov</a> e-mail account.

If your product meets the definition of a medical device, it will be regulated as a device.

A medical device is defined in Section 201(h) of the Food, Drug &amp; Cosmetic Act (FD&amp;C Act; or <a href="http://uscode.house.gov/view.xhtml?req=%28title:21%20section:321%20edition:prelim%29%20OR%20%28granuleid:USC-prelim-title21-section321%29&f=treesort&edition=prelim&num=0&jumpTo=true" data-saferedirecturl="https://www.google.com/url?q=http://uscode.house.gov/view.xhtml?req%3D%2528title:21%2520section:321%2520edition:prelim%2529%2520OR%2520%2528granuleid:USC-prelim-title21-section321%2529%26f%3Dtreesort%26edition%3Dprelim%26num%3D0%26jumpTo%3Dtrue&source=gmail&ust=1528214460318000&usg=AFQjCNE_WrMHiSD0QB-x_VuhdqsbWdWg2A">21 USC 321(h)</a>) as "an instrument, apparatus, implement, machine, contrivance, implant, in-vitro reagent, or other similar or related article, including any component, part, or accessory, which is ... <strong>intended for use</strong> in the <strong>diagnosis</strong> of disease or other conditions, or in the <strong>cure, mitigation, treatment, or prevention</strong> of disease in man or other animals, or [which is] <strong>intended to affect</strong> the <strong>structure or any function of the body</strong> of man or other animals ... ."

Other useful information on device determination can be found at the <a href="http://www.fda.gov/AboutFDA/Transparency/Basics/ucm211822.htm" data-saferedirecturl="https://www.google.com/url?q=http://www.fda.gov/AboutFDA/Transparency/Basics/ucm211822.htm&source=gmail&ust=1528214460318000&usg=AFQjCNHnZXHQG66Jy56XBBK19U3wWXNkiQ">What is a medical device</a>, <a href="http://www.fda.gov/MedicalDevices/DeviceRegulationandGuidance/Overview/ClassifyYourDevice/ucm051512.htm" data-saferedirecturl="https://www.google.com/url?q=http://www.fda.gov/MedicalDevices/DeviceRegulationandGuidance/Overview/ClassifyYourDevice/ucm051512.htm&source=gmail&ust=1528214460318000&usg=AFQjCNELQ69HqimK6JKlYTjuS4uRxeEbyw">Is The Product A Medical Device</a> and the <a href="http://www.fda.gov/medicaldevices/deviceregulationandguidance/overview/classifyyourdevice/ucm051521.htm" data-saferedirecturl="https://www.google.com/url?q=http://www.fda.gov/medicaldevices/deviceregulationandguidance/overview/classifyyourdevice/ucm051521.htm&source=gmail&ust=1528214460318000&usg=AFQjCNFXkA4qjFOwUNpNC-LzR4f-1N21xw">Device – Not a Device</a> webpages.

For regulatory information about your medical device of interest, please search the <a href="https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPCD/classification.cfm" data-saferedirecturl="https://www.google.com/url?q=https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPCD/classification.cfm&source=gmail&ust=1528214460318000&usg=AFQjCNFtfMeSjvrz2Ga8OJwHGAqutNvLnw">Product Classification</a> and <a href="https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfRL/rl.cfm" data-saferedirecturl="https://www.google.com/url?q=https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfRL/rl.cfm&source=gmail&ust=1528214460318000&usg=AFQjCNF86NGKlRdHx-tLrLYoFU1TEDrvjg">Establishment Registration &amp; Device Listing</a> databases to check if a device similar to your product is listed with FDA.  I found a list of <a href="https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPCD/classification.cfm" data-saferedirecturl="https://www.google.com/url?q=https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPCD/classification.cfm&source=gmail&ust=1528214460318000&usg=AFQjCNFtfMeSjvrz2Ga8OJwHGAqutNvLnw">speech</a> related devices on the <a href="https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPCD/classification.cfm" data-saferedirecturl="https://www.google.com/url?q=https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPCD/classification.cfm&source=gmail&ust=1528214460318000&usg=AFQjCNFtfMeSjvrz2Ga8OJwHGAqutNvLnw">Product Classification</a>database. You can use this database to search for other products you plan to import into the U.S.

If you are still unable to determine whether your product is a medical device, please contact the <a href="https://www.fda.gov/AboutFDA/CentersOffices/OfficeofMedicalProductsandTobacco/CDRH/" data-saferedirecturl="https://www.google.com/url?q=https://www.fda.gov/AboutFDA/CentersOffices/OfficeofMedicalProductsandTobacco/CDRH/&source=gmail&ust=1528214460318000&usg=AFQjCNHQJWTSgK4IryA7e-1laVB33VPjMw">Center for Devices and Radiological Health</a> (<strong>CDRH</strong>) Device Determination Officers, Office of Compliance, via e-mail at<a href="mailto:DeviceDetermination@fda.hhs.gov">DeviceDetermination@fda.hhs.gov</a> for their determination. Within your email, please include a complete description of your product and its intended use, as well as any draft promotional material and labeling that you might already have.  Please note that they do not determine the classification of a device nor do they determine whether a premarket application is required.  The Office of Compliance will only provide their determination of whether or not your product is a medical device.

If you have more software specific questions I would recommend you email our software experts at <a href="mailto:digitalhealth@fda.hhs.gov">digitalhealth@fda.hhs.gov</a>.

Meanwhile, here is a list of digital health related references.
<ul>
	<li><a href="http://www.fda.gov/MedicalDevices/DeviceRegulationandGuidance/GuidanceDocuments/ucm089543.htm" data-saferedirecturl="https://www.google.com/url?q=http://www.fda.gov/MedicalDevices/DeviceRegulationandGuidance/GuidanceDocuments/ucm089543.htm&source=gmail&ust=1528214460318000&usg=AFQjCNFqpYSFHaN67nH7QU4vV_zr5rip0g">Guidance for the Content of Premarket Submissions for Software Contained in Medical Devices</a></li>
	<li><a href="http://www.fda.gov/MedicalDevices/DeviceRegulationandGuidance/GuidanceDocuments/ucm085281.htm" data-saferedirecturl="https://www.google.com/url?q=http://www.fda.gov/MedicalDevices/DeviceRegulationandGuidance/GuidanceDocuments/ucm085281.htm&source=gmail&ust=1528214460318000&usg=AFQjCNHzXlvU-WqNTTWaZB78uRFrdCMo8w">General Principles of Software Validation; Final Guidance for Industry and FDA Staff</a></li>
	<li><a href="http://www.fda.gov/MedicalDevices/DeviceRegulationandGuidance/GuidanceDocuments/ucm077812.htm" data-saferedirecturl="https://www.google.com/url?q=http://www.fda.gov/MedicalDevices/DeviceRegulationandGuidance/GuidanceDocuments/ucm077812.htm&source=gmail&ust=1528214460318000&usg=AFQjCNEhuxPxcK7d3JTQ0vJWbOvHSJUVrg">Guidance for Industry - Cybersecurity for Networked Medical Devices Containing Off-the-Shelf (OTS) Software</a></li>
	<li><a href="http://www.fda.gov/downloads/MedicalDevices/DeviceRegulationandGuidance/GuidanceDocuments/UCM073779.pdf" data-saferedirecturl="https://www.google.com/url?q=http://www.fda.gov/downloads/MedicalDevices/DeviceRegulationandGuidance/GuidanceDocuments/UCM073779.pdf&source=gmail&ust=1528214460318000&usg=AFQjCNGhyKjz2VhKttjOjYzfBZxP5GHBkg">Guidance for Industry, FDA Reviewers and Compliance on Off-The-Shelf Software Use in Medical Devices</a></li>
	<li><a href="http://www.fda.gov/medicaldevices/digitalhealth/mobilemedicalapplications/default.htm" data-saferedirecturl="https://www.google.com/url?q=http://www.fda.gov/medicaldevices/digitalhealth/mobilemedicalapplications/default.htm&source=gmail&ust=1528214460318000&usg=AFQjCNEdoV-ginbU6fl0vy3Df2B6KwW0WA">Mobile Medical Applications</a></li>
</ul>
<ul>
	<li><a href="https://www.fda.gov/medicaldevices/digitalhealth/ucm373213.htm" data-saferedirecturl="https://www.google.com/url?q=https://www.fda.gov/medicaldevices/digitalhealth/ucm373213.htm&source=gmail&ust=1528214460318000&usg=AFQjCNFeUS-NZK5F7LvgQBigWEeXHJUDbA">Cybersecurity [Homepage]</a></li>
	<li><a href="https://www.fda.gov/downloads/medicaldevices/deviceregulationandguidance/guidancedocuments/ucm356190.pdf" data-saferedirecturl="https://www.google.com/url?q=https://www.fda.gov/downloads/medicaldevices/deviceregulationandguidance/guidancedocuments/ucm356190.pdf&source=gmail&ust=1528214460318000&usg=AFQjCNGosS8N1_YfviN-QGghzxVHh-Kq5A">Content of Premarket Submissions for Management of Cybersecurity in Medical Devices</a> (Oct. 2, 2014)</li>
	<li><a href="http://www.fda.gov/downloads/medicaldevices/deviceregulationandguidance/guidancedocuments/ucm482022.pdf" data-saferedirecturl="https://www.google.com/url?q=http://www.fda.gov/downloads/medicaldevices/deviceregulationandguidance/guidancedocuments/ucm482022.pdf&source=gmail&ust=1528214460318000&usg=AFQjCNEn9_dF0nYkVfrrxnoBQl0ywbNGGA">Postmarket Management of Cybersecurity in Medical Devices (Final - Dec. 28, 2016)</a></li>
	<li><a href="http://www.fda.gov/MedicalDevices/DeviceRegulationandGuidance/GuidanceDocuments/ucm077812.htm" data-saferedirecturl="https://www.google.com/url?q=http://www.fda.gov/MedicalDevices/DeviceRegulationandGuidance/GuidanceDocuments/ucm077812.htm&source=gmail&ust=1528214460318000&usg=AFQjCNEhuxPxcK7d3JTQ0vJWbOvHSJUVrg">Guidance for Industry - Cybersecurity for Networked Medical Devices Containing Off-the-Shelf (OTS) Software</a> (issued January 2005)</li>
	<li><a href="http://www.fda.gov/MedicalDevices/DeviceRegulationandGuidance/GuidanceDocuments/ucm070634.htm" data-saferedirecturl="https://www.google.com/url?q=http://www.fda.gov/MedicalDevices/DeviceRegulationandGuidance/GuidanceDocuments/ucm070634.htm&source=gmail&ust=1528214460318000&usg=AFQjCNFRwA-d374EClLBMHWwdFxBhjYAZQ">Information for Healthcare Organizations about FDA's "Guidance         for Industry: Cybersecurity for Networked Medical Devices          Containing Off-The-Shelf (OTS) Software”</a></li>
</ul>
Meanwhile, I will provide you with information on how to market a medical device in the U.S.

<strong>Registration and Listing</strong>

To register with FDA, please review the <a href="https://www.fda.gov/medicaldevices/deviceregulationandguidance/howtomarketyourdevice/registrationandlisting/default.htm" data-saferedirecturl="https://www.google.com/url?q=https://www.fda.gov/medicaldevices/deviceregulationandguidance/howtomarketyourdevice/registrationandlisting/default.htm&source=gmail&ust=1528214460318000&usg=AFQjCNHyEZJqvQT9ZULPkAQxW6T2jBBpLQ">Device Registration and Listing</a>, <a href="https://www.fda.gov/MedicalDevices/DeviceRegulationandGuidance/HowtoMarketYourDevice/RegistrationandListing/ucm053165.htm" data-saferedirecturl="https://www.google.com/url?q=https://www.fda.gov/MedicalDevices/DeviceRegulationandGuidance/HowtoMarketYourDevice/RegistrationandListing/ucm053165.htm&source=gmail&ust=1528214460319000&usg=AFQjCNFGrznaiFOPNKd-FFvOc-kaNqzIUw">Who Must Register, List and Pay the Fee</a> webpages and follow the instructions on <a href="https://www.fda.gov/MedicalDevices/DeviceRegulationandGuidance/HowtoMarketYourDevice/RegistrationandListing/ucm053185.htm" data-saferedirecturl="https://www.google.com/url?q=https://www.fda.gov/MedicalDevices/DeviceRegulationandGuidance/HowtoMarketYourDevice/RegistrationandListing/ucm053185.htm&source=gmail&ust=1528214460319000&usg=AFQjCNE5_X_u48IplePK2Z4uvXAh_8aP5Q">How to Register and List</a>. You should also review information on <a href="https://www.fda.gov/ForIndustry/ImportProgram/EntryProcess/default.htm" data-saferedirecturl="https://www.google.com/url?q=https://www.fda.gov/ForIndustry/ImportProgram/EntryProcess/default.htm&source=gmail&ust=1528214460319000&usg=AFQjCNF1HHNjtWqctKZaJuFo4iqzE8Zy1Q">Entry Process</a> and <a href="https://www.fda.gov/medicaldevices/deviceregulationandguidance/importingandexportingdevices/ucm050126.htm" data-saferedirecturl="https://www.google.com/url?q=https://www.fda.gov/medicaldevices/deviceregulationandguidance/importingandexportingdevices/ucm050126.htm&source=gmail&ust=1528214460319000&usg=AFQjCNEibCwau-LZDO0BdQXbDUcCLOxxCQ">Importing into the U.S</a>.

It is the responsibility of manufacturers to <a href="https://www.fda.gov/MedicalDevices/DeviceRegulationandGuidance/Overview/ClassifyYourDevice/default.htm" data-saferedirecturl="https://www.google.com/url?q=https://www.fda.gov/MedicalDevices/DeviceRegulationandGuidance/Overview/ClassifyYourDevice/default.htm&source=gmail&ust=1528214460319000&usg=AFQjCNH5wfScx7TiClQfYcHiKkPv5GZ0SA">classify</a> their medical devices.

Medical devices are classified based on intended use, risk and the level of control necessary to provide reasonable assurance of their safety and effectiveness. There are three regulatory classes of medical devices: Class I, Class II, or Class III. The regulatory class of a device type is defined in Section 513(a) of the <a href="https://www.fda.gov/RegulatoryInformation/LawsEnforcedbyFDA/FederalFoodDrugandCosmeticActFDCAct/FDCActChapterVDrugsandDevices/ucm2016707.htm" data-saferedirecturl="https://www.google.com/url?q=https://www.fda.gov/RegulatoryInformation/LawsEnforcedbyFDA/FederalFoodDrugandCosmeticActFDCAct/FDCActChapterVDrugsandDevices/ucm2016707.htm&source=gmail&ust=1528214460319000&usg=AFQjCNFydo1d9poYEFVSi_j98T-xUbRQ7w">Federal Food, Drug and Cosmetic Act (FD&amp;C Act)</a> (21 U.S.C. 360c(a)). Review the information on <a href="https://www.fda.gov/medicaldevices/deviceregulationandguidance/overview/generalandspecialcontrols/default.htm" data-saferedirecturl="https://www.google.com/url?q=https://www.fda.gov/medicaldevices/deviceregulationandguidance/overview/generalandspecialcontrols/default.htm&source=gmail&ust=1528214460319000&usg=AFQjCNGqqOV7FlHiC7-KF1t9J6AVFtyGpA">Regulatory Controls</a> to learn about the types of regulatory controls applicable to each class of medical device.

If you need help with classifying your device, you can submit a <a href="https://www.fda.gov/downloads/medicaldevices/deviceregulationandguidance/guidancedocuments/ucm209851.pdf" data-saferedirecturl="https://www.google.com/url?q=https://www.fda.gov/downloads/medicaldevices/deviceregulationandguidance/guidancedocuments/ucm209851.pdf&source=gmail&ust=1528214460319000&usg=AFQjCNHuNzcaoq1x83KS0riPXM3wIl4enA">Request for Classification (513(g))</a>. The 513(g) request fee is on the <a href="https://www.fda.gov/ForIndustry/UserFees/MedicalDeviceUserFee/ucm573383.htm" data-saferedirecturl="https://www.google.com/url?q=https://www.fda.gov/ForIndustry/UserFees/MedicalDeviceUserFee/ucm573383.htm&source=gmail&ust=1528214460319000&usg=AFQjCNF0cpzb6riRuRs1Ss-yr_GF9_ndxg">FY 2018 MDUFA User Fees</a> list. If you wish to directly contact the Office of Device Evaluation, please refer to the CDRH <a href="http://www.fda.gov/AboutFDA/CentersOffices/OfficeofMedicalProductsandTobacco/CDRH/CDRHOffices/ucm127854.htm" data-saferedirecturl="https://www.google.com/url?q=http://www.fda.gov/AboutFDA/CentersOffices/OfficeofMedicalProductsandTobacco/CDRH/CDRHOffices/ucm127854.htm&source=gmail&ust=1528214460319000&usg=AFQjCNHPVbPSCePFSG51ah6HEgRE2SgY9A">online directory</a> for the appropriate contact information.

If you qualify as a “small business,” you will be eligible for a reduced fee for some types of CDRH submissions that require a user fee. Please review the<a href="https://www.fda.gov/medicaldevices/deviceregulationandguidance/howtomarketyourdevice/premarketsubmissions/ucm577696.htm" data-saferedirecturl="https://www.google.com/url?q=https://www.fda.gov/medicaldevices/deviceregulationandguidance/howtomarketyourdevice/premarketsubmissions/ucm577696.htm&source=gmail&ust=1528214460319000&usg=AFQjCNGKfARYKJbuwrHp8YLdjOEH4T3OhQ">Small Business Determination Program</a> webpage, and the <a href="http://www.fda.gov/ucm/groups/fdagov-public/@fdagov-meddev-gen/documents/document/ucm456779.pdf" data-saferedirecturl="https://www.google.com/url?q=http://www.fda.gov/ucm/groups/fdagov-public/@fdagov-meddev-gen/documents/document/ucm456779.pdf&source=gmail&ust=1528214460319000&usg=AFQjCNE54YXk0_-jz37ah07t9EyI11H4dg">FY 2018 Medical Device User Fee Small Business Qualification and Certification</a> guidance document for information regarding eligibility and the application process. A small business is defined as a business, including its affiliates, whose gross receipts and sales are less than <strong>$100 million </strong>for the most recent tax year.

If a device requires premarket application submission, the owner or operator should send to FDA the required premarket submission such as: <a href="https://www.fda.gov/medicaldevices/deviceregulationandguidance/howtomarketyourdevice/premarketsubmissions/premarketnotification510k/default.htm" data-saferedirecturl="https://www.google.com/url?q=https://www.fda.gov/medicaldevices/deviceregulationandguidance/howtomarketyourdevice/premarketsubmissions/premarketnotification510k/default.htm&source=gmail&ust=1528214460319000&usg=AFQjCNGWsklmjNiIXu5Hqoemk-HkfdhyWw">Premarket Notification 510(k),</a> <a href="https://www.fda.gov/medicaldevices/deviceregulationandguidance/howtomarketyourdevice/premarketsubmissions/premarketapprovalpma/default.htm" data-saferedirecturl="https://www.google.com/url?q=https://www.fda.gov/medicaldevices/deviceregulationandguidance/howtomarketyourdevice/premarketsubmissions/premarketapprovalpma/default.htm&source=gmail&ust=1528214460319000&usg=AFQjCNHR9Xt1I0tQIRvnCmTEABT4r5Vm9Q">Premarket Approval (PMA)</a>, <a href="https://www.fda.gov/medicaldevices/deviceregulationandguidance/howtomarketyourdevice/premarketsubmissions/humanitariandeviceexemption/default.htm" data-saferedirecturl="https://www.google.com/url?q=https://www.fda.gov/medicaldevices/deviceregulationandguidance/howtomarketyourdevice/premarketsubmissions/humanitariandeviceexemption/default.htm&source=gmail&ust=1528214460319000&usg=AFQjCNH9jLw6wIjbL0dvrwwIIPLqATn2GA">Humanitarian Device Exemption</a> (HDE) etc. Review <a href="https://www.fda.gov/MedicalDevices/DeviceRegulationandGuidance/HowtoMarketYourDevice/default.htm" data-saferedirecturl="https://www.google.com/url?q=https://www.fda.gov/MedicalDevices/DeviceRegulationandGuidance/HowtoMarketYourDevice/default.htm&source=gmail&ust=1528214460319000&usg=AFQjCNEmcLuA1PdmP_0UxxTZygEPjur7VA">How to Study and Market Your Device</a> for information on premarket submissions. Note that most Class I devices and a few Class II devices are <a href="https://www.fda.gov/MedicalDevices/DeviceRegulationandGuidance/Overview/ClassifyYourDevice/ucm051549.htm" data-saferedirecturl="https://www.google.com/url?q=https://www.fda.gov/MedicalDevices/DeviceRegulationandGuidance/Overview/ClassifyYourDevice/ucm051549.htm&source=gmail&ust=1528214460319000&usg=AFQjCNEfhEnVSkQKXp7rGcnpEdfliZLS6Q">exempt</a> from the <a href="https://www.fda.gov/medicaldevices/deviceregulationandguidance/howtomarketyourdevice/premarketsubmissions/premarketnotification510k/default.htm" data-saferedirecturl="https://www.google.com/url?q=https://www.fda.gov/medicaldevices/deviceregulationandguidance/howtomarketyourdevice/premarketsubmissions/premarketnotification510k/default.htm&source=gmail&ust=1528214460319000&usg=AFQjCNGWsklmjNiIXu5Hqoemk-HkfdhyWw">premarket notification 510(k)</a>requirements, subject to the limitations on exemptions. Please review the<a href="https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpcd/315.cfm" data-saferedirecturl="https://www.google.com/url?q=https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpcd/315.cfm&source=gmail&ust=1528214460319000&usg=AFQjCNF89F6UeEf7BvPBzxMoq7gKnVnWXA">Medical Device Exemptions</a> requirements.

Finally to legally market a medical device in the U.S., <strong>manufacturers must register</strong> their firms and list their devices with FDA. Manufacturers also have the opportunity to market devices, which do not require a premarket submission, for up to 30 days before they register and list with FDA.Registration is done annually. It is the responsibility of manufacturers to meet all FDA requirements before registering and listing. <strong>Importers</strong> too should register with FDA, but they do not have to list products. Importers must ensure that their foreign manufacturers or vendors have registered and listed with FDA. <strong>Foreign firms exporting devices to the U.S. should have a U.S. based agent</strong>. For more information on marketing a device in the U.S., please review the <a href="https://www.fda.gov/medicaldevices/deviceregulationandguidance/overview/default.htm" data-saferedirecturl="https://www.google.com/url?q=https://www.fda.gov/medicaldevices/deviceregulationandguidance/overview/default.htm&source=gmail&ust=1528214460319000&usg=AFQjCNG3f8DNUz0oDakQ4edKF3aUoieLTA">Overview of Device Regulation</a>, and <a href="http://www.fda.gov/training/cdrhlearn/default.htm" data-saferedirecturl="https://www.google.com/url?q=http://www.fda.gov/training/cdrhlearn/default.htm&source=gmail&ust=1528214460319000&usg=AFQjCNFfaMt8-nJtkl9GQETsgCFZRw7n1w">CDRH Learn</a>webpages.

The Annual Establishment Registration Fee for FY 2018 will is $4,624. See <a href="https://www.fda.gov/forindustry/userfees/medicaldeviceuserfee/ucm452519.htm" data-saferedirecturl="https://www.google.com/url?q=https://www.fda.gov/forindustry/userfees/medicaldeviceuserfee/ucm452519.htm&source=gmail&ust=1528214460319000&usg=AFQjCNFuT58ME4xQTmxb_EROOpK45vP8ag">FY 2018 MDUFA User Fees</a>.

Please note that not all medical devices legally marketed in the U.S. are considered FDA “approved.” The term FDA “approved device” specifically refers to <a href="https://www.fda.gov/medicaldevices/deviceregulationandguidance/howtomarketyourdevice/premarketsubmissions/premarketapprovalpma/default.htm" data-saferedirecturl="https://www.google.com/url?q=https://www.fda.gov/medicaldevices/deviceregulationandguidance/howtomarketyourdevice/premarketsubmissions/premarketapprovalpma/default.htm&source=gmail&ust=1528214460319000&usg=AFQjCNHR9Xt1I0tQIRvnCmTEABT4r5Vm9Q">Premarket Approval (PMA)</a>. PMA devices are usually Class III devices. Similarly, the term FDA “cleared device” specifically refers to<a href="https://www.fda.gov/medicaldevices/deviceregulationandguidance/howtomarketyourdevice/premarketsubmissions/premarketnotification510k/default.htm" data-saferedirecturl="https://www.google.com/url?q=https://www.fda.gov/medicaldevices/deviceregulationandguidance/howtomarketyourdevice/premarketsubmissions/premarketnotification510k/default.htm&source=gmail&ust=1528214460319000&usg=AFQjCNGWsklmjNiIXu5Hqoemk-HkfdhyWw">Premarket Notification 510(k)</a>. 510(k) devices are usually Class II devices and a few Class I devices.. Manufacturers are not allowed use the terms “approved” or “cleared” to describe devices that have not successfully gone through the respective PMA and 510(k) submission processes. Devices not requiring premarket submission can be marketed if a registered manufacturer lists them with FDA. Manufactures can also market such devices up to 30 days prior to listing them with FDA.

&nbsp;

Sincerely,

Division of Industry and Consumer Education
Office of Communication and Education

Center for Devices and Radiological Health

U.S. Food and Drug Administration

&nbsp;
<h2>Wed, Apr 25, 10:58 AM</h2>
&nbsp;

<em>Hi Joe, </em>

<em>It’s been a while – but at last there has been a response from the FDA !</em>

<em>Unfortunately the response has come from DICE – a response from Device Determination would have been more helpful !</em>

<em>However, referring to the definition below (linked from the email)</em>

<em>(h) The term "device" (except when used in paragraph (n) of this section and in sections 331(i), 343(f), 352(c), and 362(c) of this title) means an instrument, apparatus, implement, machine, contrivance, implant, in vitro reagent, or other similar or related article, including any component, part, or accessory, which is-</em>

<em>(1) recognized in the official National Formulary, or the United States Pharmacopeia, or any supplement to them,</em>

<em>(2) intended for use in the diagnosis of disease or other conditions, or in the cure, mitigation, treatment, or prevention of disease, in man or other animals, or</em>

<em>(3) intended to affect the structure or any function of the body of man or other animals, and</em>

<em>I suggest that it would be reasonable to state that a speech aid does not fit in the definition of 1-3 above, so is not a medical device.</em>

<em>Please consider this email below, and provide feedback ?</em>

<em>The interpretation above is informal – Patrice is away this week, but when she is back next week, I will discuss the next step – in Emergo an internal peer review is required to provide a determination of your device being a medical device or not.</em>

<em>Kind regards</em>

<em>Brian</em>
<h2>Thu, Apr 26, 10:56 AM</h2>
<div dir="ltr">

That's somehow worse... I'd assumed they'd burned it, rather than this simply the length of their backlog.
<div></div>
<div>Let's see what Patrice thinks...</div>
</div>
<div></div>
<div>Joe</div>
<div></div>
<h2>Fri, May 4, 2:39 PM</h2>
<div>Hi Joe,</div>
<div>

I hope all is well.  I have not had any other informal device classification inquiries (for other clients) since last year, so I am not certain if they are having a substantial backlog.  I can ask again internally with our US team if they have any recent feedback. I am also wondering if the FDA had just crossed it off their list (or forgot about it) until Brian sent a follow up.

I see that Brian has suggested that it would be reasonable to state that a speech aid does not fit in the definition of 1-3 below, so is not a medical device.  <strong>I</strong><strong>f you would like for Brian to research this further to make a formal (peer-reviewed) report and opinion, we could add around 4 hours to the project via a scope change.</strong>

Please let us know how you would like to proceed.

Best regards,

<strong>Patrice </strong>

</div>
&nbsp;
<h2>Tue, May 8, 3:12 PM</h2>
Bit confused, is that:  "Brain can spend four hours writing a report for you" or "Brian can spend four hours writing a report and sending it to the FDA"?

Joe
<h2></h2>
<h2>Tue, May 8, 3:40 PM</h2>
Brian can write a report for you.  He can do a more in-depth research and provide a formal advice/standpoint (from <span class="il">Emergo</span>’s point of view).

&nbsp;
<h2>Tue, May 8, 3:46 PM</h2>
I understood we are paying you because you know this area already.  Why do you need four more hours to make a recommendation?
<div>We put a lot of faith in you, on a project that is incredibly important to us, and it looks a lot like we have nothing to show for it.</div>
<div></div>
<div>Joe</div>
<h2>Tue, May 8, 4:21 PM</h2>
<div>

Hi Joe,

We certainly understand your frustration as the FDA did not provide conclusive answers.  I can assure you that your business success is important to Emergo and we endeavor to support you however possible.

The initial proposal (161007-57210) was for Emergo to determine if the technology would be classified as a Medical Device under the MDD.  Emergo recommended preparing a document to be sent to the UK Competent Authority (MHRA) to ask for their determination of the classification.  We had up to 5 hours budgeted for this activity.  Brian provided this deliverable (classification letter for the MHRA) in October 2016 and MHRA feedback was discussed in Feb 2017.

After the initial deliverable was completed, you engaged Brian to assist with reviewing US regulations under the remaining budget.  Brian conducted a search of the FDA databases/reviewed competitors and, not finding anything related to speech or speaking assistance, determined the next logical step would be to submit an informal request for determination to the FDA.  Brian drafted and sent the initial email to FDA Device Determination along with numerous follow-ups last year, finally drawing a conclusion from the FDA feedback we received that it would be reasonable to state that a speech aid does not fit in the definition of 1-3 the FDA had listed, suggesting it may not be a medical device. Since there was limited budget from the initial ad hoc, Brian could not conduct a more in-depth review and instead supported as I’ve outlined here.

In order to provide an alternative approach to continuing to contact the FDA repeatedly (to no avail), we proposed a formal Emergo report.  We base our approach on the experience we gain across many projects, but we do bespoke research and write reports for each customer since we cannot and do not claim to have the same understanding as the regulators.  Therefore, we quoted the additional hours.  Typically for a regulatory research project (from scratch), we quote up to 20 hours, so the 5 hours we quoted here took into account that Brian was already familiar with your product and had been working on the MHRA and FDA requests.

We look forward to your feedback on how you would like to proceed.

Best regards,

<strong>Patrice</strong>

</div>
---------

&nbsp;

&nbsp;
<h6></h6>
&nbsp;
