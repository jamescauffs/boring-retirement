"""Builds the Boring Retirement static site into ../site. Usage: python3 build.py [--preview]"""
import pathlib
import sys

OUT = pathlib.Path(__file__).resolve().parent.parent / "site"
PREVIEW = "--preview" in sys.argv
BASE = "https://boringretirement.com/"
EMAIL = "james@boringretirement.com"

SEARCH = (
    '<meta name="claude:search" content="Draft website for Boring Retirement, an insurance-only retirement '
    "income brand with a deadpan voice. Pages: home with an excitement gauge that stays on boring, a library "
    "of short retirement explainers, how it works, about, contact, privacy policy and disclosures. Navy and "
    'cream layout with large serif headlines.">\n'
)

LAYOUT = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%%TITLE%%</title>
%%SEARCH%%<meta name="description" content="%%DESC%%">
<link rel="canonical" href="%%CANON%%">
<meta property="og:type" content="website">
<meta property="og:title" content="%%TITLE%%">
<meta property="og:description" content="%%DESC%%">
<meta property="og:image" content="https://boringretirement.com/assets/img/share.jpg">
<meta name="theme-color" content="#132238">
<link rel="icon" type="image/png" sizes="32x32" href="assets/img/favicon-32.png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="stylesheet" href="assets/css/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Boring Retirement home">
      <img src="assets/img/logo-stacked-notagline-cream.png" alt="Boring Retirement" width="480" height="208">
    </a>
    <nav class="nav" aria-label="Main">
      <a href="library.html"%%CUR_LIBRARY%%>The library</a>
      <a href="how-it-works.html"%%CUR_HOW%%>How it works</a>
      <a href="about.html"%%CUR_ABOUT%%>About</a>
      <a class="nav-cta" href="contact.html"%%CUR_CONTACT%%>Contact</a>
    </nav>
  </div>
</header>
<main id="main">
%%BODY%%
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-top">
      <div>
        <img class="footer-logo" src="assets/img/logo-horizontal-cream.png" alt="Boring Retirement. Boring on purpose." width="960" height="243">
      </div>
      <div>
        <h2>Site</h2>
        <ul>
          <li><a href="library.html">The library</a></li>
          <li><a href="how-it-works.html">How it works</a></li>
          <li><a href="about.html">About James</a></li>
          <li><a href="contact.html">Contact</a></li>
          <li><a href="disclosures.html">Disclosures</a></li>
          <li><a href="privacy.html">Privacy policy</a></li>
        </ul>
      </div>
      <div>
        <h2>Contact</h2>
        <ul>
          <li>James Caufield</li>
          <li><a href="mailto:%%EMAIL%%">%%EMAIL%%</a></li>
          <li>Orlando area, Florida</li>
        </ul>
      </div>
    </div>
    <div class="disclosure">
      <p>Boring Retirement is a trade name of Faith Financial Solutions LLC. James Caufield, licensed insurance agent. Florida License W872105 · NPN 20381285. Insurance products only. Not investment, tax, or legal advice. Guarantees, if any, are based on the claims-paying ability of the issuing insurance company.</p>
      <p>Not affiliated with or endorsed by the Social Security Administration, Medicare or any government agency. The content on this site is educational and is not a recommendation to buy any product. By contacting us, you may be offered information about insurance products, including annuities.</p>
      <p>© 2026 Faith Financial Solutions LLC. All rights reserved.</p>
    </div>
    <p class="left-boring">This page intentionally left boring.</p>
  </div>
</footer>
<script src="assets/js/site.js"></script>
</body>
</html>
"""

CTA = """<section class="band">
  <div class="wrap doc">
    <p class="rail">Start here</p>
    <div class="stack">
      <h2>Have the least exciting conversation of your year.</h2>
      <p class="lede prose">If you're within ten years of retiring, or already there, tell me a little about your situation. I'll ask questions, answer yours and tell you whether insurance has any place in it. No pitch.</p>
      <div class="btn-row"><a class="btn" href="contact.html">Start a conversation</a></div>
    </div>
  </div>
</section>"""

LIBRARY_ITEMS = [
    ("annuity-in-two-sentences", "What an annuity is, in two sentences", "Annuity honesty", "1 min"),
    ("seven-questions", "Seven questions to ask before you buy any annuity", "Annuity honesty", "3 min"),
    ("order-of-years", "Why the order of good and bad years matters", "Retirement income", "2 min"),
    ("social-security", "Social Security: what changes if you wait", "Decisions", "3 min"),
    ("pension-or-lump-sum", "Pension or lump sum? Read this first.", "Decisions", "3 min"),
    ("rmds", "Required minimum distributions, in plain English", "Taxes, education only", "2 min"),
    ("medicare-surcharge", "The Medicare surcharge that follows your tax return", "Taxes, education only", "2 min"),
]
CATALOG = '<ul class="catalog">\n' + "".join(
    f'  <li><a href="library.html#{i}"><span class="t">{t}</span><span class="s">{s}</span><span class="m">{m}</span></a></li>\n'
    for i, t, s, m in LIBRARY_ITEMS
) + "</ul>"

JOBS_ROWS = [
    ("Pay the bills", "Income for the essentials: housing, food, utilities, insurance.", "yes", "Often"),
    ("Look after a spouse", "What the survivor lives on when one income stops.", "yes", "Often"),
    ("Leave something behind", "Money meant for family or a cause, set up so it gets there.", "yes", "Sometimes"),
    ("Handle the later years", "Care costs later in life.", "yes", "Sometimes"),
    ("Stay within reach", "Cash for the roof, the car and the unplanned.", "no", "No"),
    ("Grow for later", "Money you won't touch for a long time.", "no", "No"),
]
JOBS_TABLE = """<figure class="figure">
  <div class="table-scroll">
  <table>
    <thead><tr><th scope="col">The job</th><th scope="col">What it's for</th><th scope="col">Is insurance the tool?</th></tr></thead>
    <tbody>
""" + "".join(
    f'      <tr><th scope="row">{j}</th><td>{d}</td><td class="{c}">{a}</td></tr>\n' for j, d, c, a in JOBS_ROWS
) + """    </tbody>
  </table>
  </div>
  <figcaption>Fig. 1. Assets by Purpose. Each job gets its own money. Insurance suits some jobs and not others.</figcaption>
</figure>"""

GAUGE = """<div class="gauge" id="gauge">
        <svg viewBox="-50 -6 420 196" role="img" aria-label="A dial showing today's excitement level. The needle rests on boring.">
          <path class="arc" d="M30 170 A130 130 0 0 1 290 170"/>
          <path class="arc-boring" d="M30 170 A130 130 0 0 1 54.83 93.59"/>
          <line class="tick" x1="52" y1="91.5" x2="68" y2="103"/>
          <line class="tick" x1="118.8" y1="43" x2="124.8" y2="61.5"/>
          <line class="tick" x1="201.2" y1="43" x2="195.2" y2="61.5"/>
          <line class="tick" x1="268" y1="91.5" x2="252" y2="103"/>
          <text class="on" x="10" y="126" text-anchor="middle">Boring</text>
          <text x="66" y="44" text-anchor="middle">Mild</text>
          <text x="160" y="14" text-anchor="middle">Lively</text>
          <text x="254" y="44" text-anchor="middle">Thrilling</text>
          <text x="312" y="126" text-anchor="middle">Alarming</text>
          <line class="needle" x1="160" y1="170" x2="160" y2="62"/>
          <circle class="hub" cx="160" cy="170" r="9"/>
        </svg>
        <p class="gauge-readout">Today's excitement level: boring.</p>
        <p class="gauge-date" id="gauge-date">Same as yesterday.</p>
        <button class="btn quiet" id="gauge-btn" type="button">Make it more exciting</button>
        <p class="gauge-reply" id="gauge-reply" aria-live="polite"></p>
      </div>"""

HOME = """<section class="navy hero">
  <div class="wrap hero-grid">
    <div class="stack">
      <h1>Nothing exciting happens here.</h1>
      <p class="lede">That's the whole idea. I help people near retirement settle the money part: the income, the taxes and the one-time decisions. Then it can be boring, and the rest of your life doesn't have to be.</p>
      <div class="btn-row">
        <a class="btn" href="contact.html">Start a conversation</a>
        <a class="btn quiet" href="library.html">Read the library</a>
      </div>
      <p class="hero-meta">James Caufield, licensed insurance agent and Tax Planning Certified Professional (TPCP®). Florida License W872105.</p>
    </div>
    %%GAUGE%%
  </div>
</section>
<nav class="navy toc" aria-label="On this page">
  <div class="wrap">
    <span>On this page</span>
    <a href="#why">Why boring</a>
    <a href="#rules">House rules</a>
    <a href="#what">What I do</a>
    <a href="#taxes">The tax part</a>
    <a href="#library">The library</a>
    <a href="#about">Who's behind this</a>
  </div>
</nav>

<section class="band" id="why">
  <div class="wrap doc">
    <p class="rail">Why boring</p>
    <div class="stack-lg">
      <div class="stack prose">
        <h2>Exciting is a terrible quality in a paycheck.</h2>
        <p class="lede">For forty years, money showed up every two weeks and you built a life around it. Retirement takes the paycheck away and hands you a pile of savings and a list of decisions, most of which can't be undone.</p>
        <p>I've sat with a lot of people at that moment. Hardly any of them want more. They want to stop doing arithmetic at two in the morning. They want to know the bills are handled, that a spouse would be all right, and that April won't bring a surprise.</p>
        <p>Nobody prints that feeling on a brochure, because its name is boring. It is what's left when the money part works, and it is the most valuable thing I know how to help build.</p>
      </div>
      <div class="versus">
        <div class="exciting stack">
          <h3>The exciting version</h3>
          <ul class="plain">
            <li>You check the balance before coffee.</li>
            <li>A headline decides what kind of day it is.</li>
            <li>The whole arrangement lives in one person's head.</li>
            <li>April arrives with a number nobody predicted.</li>
            <li>A stranger with a steak dinner has an idea for you.</li>
          </ul>
        </div>
        <div class="boring navy stack">
          <h3>The boring version</h3>
          <ul class="plain">
            <li>Income for the bills shows up on schedule.</li>
            <li>The news is just the news.</li>
            <li>It's written down, and your spouse has read it.</li>
            <li>You saw the tax number coming.</li>
            <li>You already know which questions to ask.</li>
          </ul>
        </div>
      </div>
      <p class="pull">Boring is what lets the rest of your life be interesting.</p>
    </div>
  </div>
</section>

<section class="band navy" id="rules">
  <div class="wrap doc">
    <p class="rail">House rules</p>
    <div class="stack-lg">
      <h2>Seven rules for staying boring</h2>
      <ol class="rules">
        <li><h3>Income should be dull.</h3><p>A paycheck is supposed to be predictable. So is whatever replaces it.</p></li>
        <li><h3>Excitement belongs in your life, not your paycheck.</h3><p>Take the trip. Spoil the grandkids. Let the money be the quiet part.</p></li>
        <li><h3>If you can't explain it in two sentences, don't buy it.</h3><p>That applies to everything I offer too.</p></li>
        <li><h3>The truth shouldn't need a free dinner.</h3><p>When the steak is free, something else is for sale.</p></li>
        <li><h3>"Do nothing" is a real answer.</h3><p>Sometimes what you already have is fine. You should hear that from people in my business more often.</p></li>
        <li><h3>Read the contract. Then read it again.</h3><p>The brochure is marketing. The contract is the product.</p></li>
        <li><h3>Decide on your own schedule.</h3><p>A sound decision is still sound next month.</p></li>
      </ol>
    </div>
  </div>
</section>

<section class="band" id="what">
  <div class="wrap doc">
    <p class="rail">What I do</p>
    <div class="stack-lg">
      <h2>Three parts of the money, settled one at a time</h2>
      <div class="three">
        <div class="stack">
          <h3>The income</h3>
          <p>What pays the bills once the paycheck stops, and which dollars are responsible for it. I call the method Assets by Purpose: every dollar gets one job.</p>
          <p><a class="link" href="how-it-works.html">How it works</a></p>
        </div>
        <div class="stack">
          <h3>The taxes</h3>
          <p>What each income decision is likely to do to your tax return, worked out before you make it, with a list of questions for your CPA.</p>
          <p><a class="link" href="#taxes">The tax part</a></p>
        </div>
        <div class="stack">
          <h3>The decisions</h3>
          <p>When to claim Social Security, which pension option to take, what a surviving spouse would live on. Each one explained until it's dull.</p>
          <p><a class="link" href="library.html">The library</a></p>
        </div>
      </div>
      <div class="aside stack prose">
        <h3>Where insurance comes in</h3>
        <p>I'm a licensed insurance agent. When part of your income should be defined by a contract, an annuity or life insurance can be the right tool, and the insurance company pays me a commission if you buy one through me. When it isn't the right tool, I'll say so.</p>
        <p>Annuities have earned much of their bad reputation. I've written down <a href="how-it-works.html#insurance">how I sort the few worth having from the rest</a>.</p>
      </div>
    </div>
  </div>
</section>

<section class="band navy" id="taxes">
  <div class="wrap doc">
    <p class="rail">The tax part</p>
    <div class="stack-lg">
      <div class="stack prose">
        <h2>Most retirement surprises arrive in April.</h2>
        <p class="lede">Income decisions and tax decisions are the same decisions. People usually find that out a year late.</p>
      </div>
      <ul class="plain prose">
        <li>When you claim Social Security changes how much of it is taxed.</li>
        <li>One large withdrawal can raise your Medicare premium two years later.</li>
        <li>Required distributions begin in your seventies whether you need the money or not.</li>
      </ul>
      <div class="stack prose">
        <h3>What the TPCP® means</h3>
        <p>I hold the Tax Planning Certified Professional designation from The American College of Financial Services. It takes three courses and proctored exams on how taxes run through financial decisions, and continuing education to keep.</p>
        <p>In practice, anything I recommend comes with a plain account of what it is likely to do to your tax return and a short list of questions to take to your CPA.</p>
        <p class="fine">I don't prepare returns or give individual tax advice. I work alongside whoever does your taxes.</p>
        <p><a class="link" href="library.html#rmds">Read the tax shelf in the library</a></p>
      </div>
    </div>
  </div>
</section>

<section class="band" id="library">
  <div class="wrap doc">
    <p class="rail">The library <span>Free to read. No email required.</span></p>
    <div class="stack-lg">
      <h2>Short, plain explanations of the decisions that come with retiring</h2>
      %%CATALOG%%
      <p><a class="link" href="library.html">Browse the whole library</a></p>
    </div>
  </div>
</section>

<section class="band" id="about">
  <div class="wrap doc">
    <p class="rail">Who's behind this</p>
    <div class="about-grid">
      <img class="portrait" src="assets/img/james-caufield.jpg" alt="James Caufield" width="900" height="900">
      <div class="stack prose">
        <h2>I'm James. I do the boring part.</h2>
        <p>I'm a husband and a father of two in the Orlando area. I got into this work after meeting too many people who walked into retirement anxious, holding a product nobody had explained to them.</p>
        <p>I'd like to do it the other way round: explain first, recommend second, and tell you when the answer is nothing.</p>
        <p><a class="link" href="about.html">More about me</a></p>
      </div>
    </div>
  </div>
</section>

<section class="band navy">
  <div class="wrap doc">
    <p class="rail">Not on this website</p>
    <div class="stack-lg">
      <ul class="strike">
        <li><s>A countdown timer</s></li>
        <li><s>A couple on a sailboat</s></li>
        <li><s>The word "secret"</s></li>
        <li><s>A pop-up asking for your email</s></li>
        <li><s>A free steak dinner</s></li>
      </ul>
      <p class="prose">If you came for any of those, this will be a letdown. A small one, with no surprises in it.</p>
    </div>
  </div>
</section>

%%CTA%%"""

ABOUT = """<section class="navy page-hero">
  <div class="wrap stack">
    <h1>I'm James. I do the boring part.</h1>
    <p class="lede">Husband, father of two, licensed insurance agent, and a firm believer that retirement income should be the dullest thing you own.</p>
  </div>
</section>

<section class="band">
  <div class="wrap doc">
    <p class="rail">How I got here</p>
    <div class="about-grid">
      <img class="portrait" src="assets/img/james-caufield.jpg" alt="James Caufield" width="900" height="900">
      <div class="stack prose">
        <p class="lede">I got my insurance license thinking it was my way into the world of finance.</p>
        <p>What I found at first was a corner of the industry built on recruiting and selling to anyone who would listen. It was transactional, and it wasn't what I had pictured. For years I stayed licensed but kept one foot out, writing a little business while I built a career in sales.</p>
        <p>What pulled me back was retirement. I got the chance to work alongside people helping families with some of the biggest money decisions of their lives: how to protect what they had spent decades saving, and how to turn it into income. For the first time I could see the difference the work made for a real family, and I went all in.</p>
        <p>The more people I met, the more I noticed a pattern. Good, hardworking people were walking into retirement anxious, unsure whether their savings would last. Many had been handed a product when what they needed was a clear strategy and someone willing to explain it.</p>
        <p>That is why I work the way I do, and why I started writing things down in the <a href="library.html">library</a>. Decisions this big deserve honesty, patience and full transparency about how everything works, including how I'm paid.</p>
        <p>I'm a husband and a father of two. More than anything, I want my kids to grow up watching their dad do the right thing, especially when it would be easier not to.</p>
      </div>
    </div>
  </div>
</section>

<section class="band navy">
  <div class="wrap doc">
    <p class="rail">The tax credential</p>
    <div class="stack prose">
      <h2>Why I went and got a tax credential</h2>
      <p>Almost everyone I talk to who is close to retiring brings up taxes: what required distributions will look like, how much of Social Security gets taxed, what a withdrawal does to a Medicare premium, what happens if the rules change.</p>
      <p>So I earned the Tax Planning Certified Professional (TPCP®) designation from The American College of Financial Services. It takes three courses with proctored exams, and continuing education to keep.</p>
      <p>It doesn't make me your tax preparer, and I don't give individual tax advice. It means I can show you what an income decision is likely to do to your return before you make it, and talk with your CPA in their language.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap doc">
    <p class="rail">How I'm paid</p>
    <div class="stack prose">
      <h2>By commission, and I'll tell you so first.</h2>
      <p>I'm a licensed insurance agent. If you buy an annuity or a life insurance policy through me, the insurance company pays me a commission. You don't pay me a fee.</p>
      <p>Commissions differ from product to product, which is a conflict of interest you should know about. It's also why I put what I'd recommend, and why, in writing before you decide anything.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap doc">
    <p class="rail">The plain facts</p>
    <ul class="facts prose">
      <li>Licensed life and annuity agent. Florida License W872105 · NPN 20381285.</li>
      <li>Tax Planning Certified Professional (TPCP®), The American College of Financial Services.</li>
      <li>More than 100 insurance clients served.</li>
      <li>Independent. I work with a range of insurance companies, not one.</li>
      <li>Based in the Orlando area, Florida.</li>
    </ul>
  </div>
</section>

%%CTA%%"""

HOW = """<section class="navy page-hero">
  <div class="wrap stack">
    <h1>Every dollar deserves a job.</h1>
    <p class="lede">I call the method Assets by Purpose. Asking one pile of money to pay the bills, last thirty years and cover a health surprise all at once is how people end up anxious. So each part of your savings gets one job.</p>
  </div>
</section>

<section class="band">
  <div class="wrap doc">
    <p class="rail">The jobs</p>
    <div class="stack-lg">
      <div class="stack prose">
        <h2>Six jobs your money has in retirement</h2>
        <p>Naming the jobs is the first step, and it usually takes one conversation. Only then does it make sense to ask which tool suits each one.</p>
      </div>
      %%JOBS%%
    </div>
  </div>
</section>

<section class="band" id="insurance">
  <div class="wrap doc">
    <p class="rail">When insurance fits <span>And when it doesn't</span></p>
    <div class="stack-lg">
      <div class="stack prose">
        <h2>Annuities have a terrible reputation. Most of it is deserved.</h2>
        <p class="lede">Some are worth it. Most aren't. Here is the short version of how I sort them.</p>
        <p>Most of what I recommend covers the first job, paying the bills: a base of income for essential expenses, with terms defined in the contract. Sometimes the right amount of insurance is none. If Social Security and a pension already cover your essentials, I'll tell you that and we can both get on with our day.</p>
      </div>
      <div class="cols-2">
        <div class="stack">
          <h3>It can fit when</h3>
          <ul class="plain">
            <li>Your essential bills are bigger than Social Security and any pension will cover.</li>
            <li>You want part of your income defined by a contract.</li>
            <li>You can leave that money alone for years.</li>
            <li>You have read the terms, including the fees and surrender charges, and they make sense to you.</li>
          </ul>
        </div>
        <div class="stack">
          <h3>It usually doesn't when</h3>
          <ul class="plain">
            <li>You may need the money soon. Most annuities charge for early withdrawals.</li>
            <li>Your essentials are already covered.</li>
            <li>It would take most of your savings.</li>
            <li>Nobody can explain what it does in two sentences.</li>
          </ul>
        </div>
      </div>
      <div class="stack">
        <h3>Walk away if it comes with any of these</h3>
        <ul class="cautions">
          <li><strong>A deadline</strong><span>"Decide by Friday" is a sales tactic. A sound product is still sound next month.</span></li>
          <li><strong>A free meal</strong><span>Someone paid for the steak, and they expect a return on it.</span></li>
          <li><strong>A shrug</strong><span>If the person selling it can't say what it costs or how they're paid, stop there.</span></li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="band navy">
  <div class="wrap doc">
    <p class="rail">The tax part</p>
    <div class="stack prose">
      <h2>Taxes come up every time.</h2>
      <p>Income decisions change your tax return: required withdrawals from retirement accounts, Medicare premiums and how much of your Social Security is taxed.</p>
      <p>As a Tax Planning Certified Professional (TPCP®), I work out what a recommendation is likely to do to your taxes before you decide, and I write down the questions worth taking to your CPA.</p>
      <p class="fine">I don't prepare returns or give individual tax advice. I work alongside whoever does your taxes.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap doc">
    <p class="rail">The process <span>About a month, at your pace</span></p>
    <div class="stack-lg">
      <h2>Four conversations. No deadline.</h2>
      <ol class="steps">
        <li><h4>Discovery</h4><p>I ask about your household, your income sources, what your essentials cost and what worries you. Rough numbers are fine. No statements needed.</p></li>
        <li><h4>My recommendation</h4><p>I show you what I'd do and why, in writing: what it costs, how I'm paid, what it does to your taxes and what the contract says.</p></li>
        <li><h4>Your questions</h4><p>You take it home, read it and poke holes in it. Bring your spouse, your CPA or your most skeptical friend.</p></li>
        <li><h4>Your decision</h4><p>Yes, no or not now. If it's yes, I handle the paperwork and stay in touch while everything is set up.</p></li>
      </ol>
    </div>
  </div>
</section>

%%CTA%%"""

ARTICLES = {
    "annuity-in-two-sentences": """<p class="lede">An annuity is a contract with an insurance company. You hand over a sum of money, and the company agrees to pay you according to terms written in the contract, often as income for a set number of years or for the rest of your life.</p>
<p>Those are the two sentences. Everything else is detail in the terms: how payments are calculated, what it costs, and what happens if you want your money back early.</p>
<h3>The three broad families</h3>
<ul>
  <li><strong>Fixed.</strong> The insurance company sets the interest rate for a period.</li>
  <li><strong>Fixed indexed.</strong> Interest is linked to a market index, within limits written into the contract.</li>
  <li><strong>Variable.</strong> The value depends on investments you choose inside the contract.</li>
</ul>
<p>If the person across the table can't tell you which family a product belongs to and how long its surrender period lasts, you have learned what you needed to know.</p>""",
    "seven-questions": """<p class="lede">Any annuity worth buying survives these questions. Ask for the answers in writing.</p>
<ol>
  <li><strong>What job is this money doing?</strong> If there is no clear answer, stop here.</li>
  <li><strong>How long is the surrender period, and what is the charge each year?</strong> This is the cost of changing your mind.</li>
  <li><strong>How much can I take out each year without a charge?</strong> Most contracts allow some. Know the number.</li>
  <li><strong>What does it cost?</strong> Ask about fees, charges for optional riders and anything built into the rates.</li>
  <li><strong>If it is for income, how is the payment calculated?</strong> When can it start, and does it continue for my spouse?</li>
  <li><strong>How much of my savings would this be?</strong> Money you may need soon does not belong in a long-term contract.</li>
  <li><strong>How are you paid for selling this?</strong> A straight answer takes one sentence.</li>
</ol>
<p>If you get a bonus offer and a deadline in place of answers, that tells you what you needed to know too.</p>""",
    "order-of-years": """<p class="lede">While you are saving, a bad year early on barely matters. Once you start withdrawing, the order of good and bad years matters a great deal.</p>
<p>The reason is simple. In a bad year you have to sell more of your savings to raise the same income, and what you sold is not there to recover when better years arrive. Two people with the same savings and the same average result over thirty years can end up in very different places, purely because one met the bad years first.</p>
<p>This goes by the name sequence-of-returns risk. It is largest in the few years either side of your retirement date.</p>
<h3>What people do about it</h3>
<ul>
  <li>Keep a cash cushion for the first years of retirement.</li>
  <li>Stay flexible, and spend a little less after a bad year.</li>
  <li>Cover essential bills with income that does not depend on selling anything: Social Security, a pension or an annuity.</li>
</ul>
<p>Each approach has trade-offs, and most people use a mix.</p>""",
    "social-security": """<p class="lede">You can claim retirement benefits as early as 62 or as late as 70. The longer you wait, the larger each monthly payment, for life.</p>
<ul>
  <li><strong>Full retirement age</strong> is 67 for anyone born in 1960 or later, and between 66 and 67 for people born earlier.</li>
  <li><strong>Claiming early</strong> permanently reduces the monthly amount. At 62, with a full retirement age of 67, the reduction is 30%.</li>
  <li><strong>Waiting past full retirement age</strong> adds 8% for each year you delay, up to age 70. After 70 there is nothing more to gain.</li>
</ul>
<h3>What tends to decide it</h3>
<ul>
  <li><strong>Health and family history.</strong> Waiting pays off the longer you live.</li>
  <li><strong>Your spouse.</strong> When one spouse dies, the survivor generally keeps the larger of the two benefits. The higher earner's claiming age can shape the survivor's income for decades.</li>
  <li><strong>What you would live on while you wait.</strong> Delaying only works if the bills are covered in the meantime.</li>
</ul>
<p>Your own figures are in your account at <a href="https://www.ssa.gov">ssa.gov</a>, based on your actual earnings record. Boring Retirement is not affiliated with the Social Security Administration.</p>""",
    "pension-or-lump-sum": """<p class="lede">This choice usually cannot be undone, so it deserves more time than the form suggests.</p>
<h3>Questions that decide it</h3>
<ul>
  <li><strong>How long might you and your spouse live?</strong> A monthly pension is worth more the longer it is paid.</li>
  <li><strong>What does the survivor option cost?</strong> A pension that continues for your spouse pays less each month. Get both numbers in writing.</li>
  <li><strong>What other lifetime income do you have?</strong> If Social Security already covers your essentials, the answer may differ from someone whose pension is the main paycheck.</li>
  <li><strong>How secure is the pension?</strong> Most private pensions are insured by a federal agency, the PBGC, up to limits.</li>
  <li><strong>Would a large sum stay intact?</strong> A lump sum has to be managed for decades. Be honest about whether you want that job.</li>
  <li><strong>What happens with taxes?</strong> A lump sum can usually be moved into an IRA without immediate tax, while taking it as cash is taxable. Confirm the details with a tax professional.</li>
</ul>
<p class="note">One more thing. People in my business often earn more when you take the lump sum. Ask anyone helping you decide how they are paid under each choice. That includes me.</p>""",
    "rmds": """<p class="lede">Money in traditional IRAs and most workplace retirement accounts has never been taxed. Required minimum distributions are how the IRS eventually collects.</p>
<ul>
  <li><strong>When they start.</strong> Age 73 today, rising to 75 for people born in 1960 or later.</li>
  <li><strong>How much.</strong> Last year's ending balance divided by a life-expectancy factor from an IRS table. The percentage rises a little every year.</li>
  <li><strong>If you miss one.</strong> The penalty is 25% of the amount you should have taken, reduced to 10% if you correct it promptly.</li>
  <li><strong>Roth IRAs.</strong> The original owner has no required distributions.</li>
</ul>
<h3>Why it matters before 73</h3>
<p>Required distributions count as income. They can raise how much of your Social Security is taxed and, two years later, what you pay for Medicare. The years between retiring and your first required distribution are when people usually look at their options with a tax professional.</p>
<p class="note">This is general education, not tax advice. Rules change, and your situation is your own. Check with a CPA or tax preparer before acting.</p>""",
    "medicare-surcharge": """<p class="lede">Medicare premiums are not the same for everyone. Above certain income levels you pay a surcharge on Part B and Part D, known as IRMAA.</p>
<ul>
  <li><strong>It looks back two years.</strong> Your 2027 premium is based on the income on your 2025 tax return.</li>
  <li><strong>It works in steps.</strong> Going one dollar over a threshold moves you into the next tier for the whole year.</li>
  <li><strong>One-time income counts.</strong> A large retirement account withdrawal, a Roth conversion or the sale of a property can each push you over for a single year.</li>
  <li><strong>The thresholds change every year.</strong> The current figures are at <a href="https://www.medicare.gov">medicare.gov</a>.</li>
</ul>
<h3>If your income has dropped</h3>
<p>If you retired or had another qualifying life change, you can ask Social Security to use your newer, lower income. The request goes on Form SSA-44.</p>
<p class="note">This is general education, not tax advice. Boring Retirement is not affiliated with Medicare or the Social Security Administration.</p>""",
}

LIBRARY = """<section class="navy page-hero">
  <div class="wrap stack">
    <h1>The Boring Library</h1>
    <p class="lede">Short explanations of the decisions that come with retiring. Free to read, no email required and no quiz at the end.</p>
  </div>
</section>

<section class="band">
  <div class="wrap doc">
    <p class="rail">On the shelves <span>Seven so far. More on the way.</span></p>
    %%CATALOG%%
  </div>
</section>

<div class="wrap">
""" + "".join(
    f"""<article class="article doc" id="{i}">
  <p class="rail">{s} <span>{m.replace(' min', '-minute read')}</span></p>
  <div class="stack prose">
    <h2>{t}</h2>
    {ARTICLES[i]}
  </div>
</article>
""" for i, t, s, m in LIBRARY_ITEMS
) + """</div>

<section class="band navy">
  <div class="wrap doc">
    <p class="rail">About the library</p>
    <div class="stack prose">
      <p>Everything here is general education. It is not a recommendation to buy, sell or replace anything, and it is not investment, tax or legal advice. I'm a licensed insurance agent, so read it with that in mind.</p>
      <p>If you'd like a topic covered, write to <a href="mailto:%%EMAIL%%">%%EMAIL%%</a>.</p>
    </div>
  </div>
</section>

%%CTA%%"""

CONTACT = """<section class="navy page-hero">
  <div class="wrap stack">
    <h1>Have the least exciting conversation of your year.</h1>
    <p class="lede">Tell me a little about your situation and I'll reply within one business day. No pitch.</p>
  </div>
</section>

<section class="band">
  <div class="wrap doc">
    <p class="rail">Send a message <span>I currently work with Florida residents, by phone or video.</span></p>
    <form class="form" id="contact-form" data-endpoint="" novalidate>
      <div class="field-row">
        <div class="field">
          <label for="first-name">First name</label>
          <input type="text" id="first-name" name="first_name" autocomplete="given-name" required>
        </div>
        <div class="field">
          <label for="last-name">Last name</label>
          <input type="text" id="last-name" name="last_name" autocomplete="family-name" required>
        </div>
      </div>
      <div class="field-row">
        <div class="field">
          <label for="email">Email</label>
          <input type="email" id="email" name="email" autocomplete="email" required>
        </div>
        <div class="field">
          <label for="phone">Phone <span class="optional">(optional)</span></label>
          <input type="tel" id="phone" name="phone" autocomplete="tel">
        </div>
      </div>
      <div class="field-row">
        <div class="field">
          <label for="retire-when">When do you expect to retire?</label>
          <select id="retire-when" name="retire_when">
            <option value="">Choose one</option>
            <option>Already retired</option>
            <option>Within 2 years</option>
            <option>In 3 to 5 years</option>
            <option>In 6 to 10 years</option>
            <option>More than 10 years away</option>
          </select>
        </div>
        <div class="field">
          <label for="savings">Roughly how much have you saved?</label>
          <select id="savings" name="savings">
            <option value="">Choose one</option>
            <option>Under $250,000</option>
            <option>$250,000 to $500,000</option>
            <option>$500,000 to $1 million</option>
            <option>More than $1 million</option>
            <option>I'd rather not say</option>
          </select>
        </div>
      </div>
      <div class="field">
        <label for="message">What would you like to talk about? <span class="optional">(optional)</span></label>
        <textarea id="message" name="message"></textarea>
      </div>
      <div class="consent">
        <input type="checkbox" id="consent" name="consent" value="yes" required>
        <label for="consent">I agree that James Caufield of Boring Retirement, a licensed insurance agent, may contact me about insurance products, including annuities, by email, phone or text at the number I provided, including calls or texts placed with automated technology. Consent is not a condition of any purchase. Message and data rates may apply. Reply STOP to opt out of texts. See the <a href="privacy.html">privacy policy</a>.</label>
      </div>
      <div><button class="btn" type="submit">Send my message</button></div>
      <p class="form-note" id="form-note" role="status" tabindex="-1" hidden></p>
    </form>
  </div>
</section>

<section class="band">
  <div class="wrap doc">
    <p class="rail">Or use email</p>
    <div class="stack prose">
      <p>Write to me directly at <a href="mailto:%%EMAIL%%">%%EMAIL%%</a>.</p>
      <p class="fine">Please don't send account statements or account numbers. Rough figures are all I need to start.</p>
    </div>
  </div>
</section>"""

PRIVACY = """<section class="navy page-hero">
  <div class="wrap stack">
    <h1>What we collect and what we do with it.</h1>
    <p class="lede">The privacy policy for boringretirement.com.</p>
  </div>
</section>

<section class="band">
  <div class="wrap doc">
    <p class="rail">Privacy policy <span>Last updated December 2026</span></p>
    <div class="stack prose">
      <p>This policy covers boringretirement.com and any forms, emails, calls or text messages connected to it. Boring Retirement is a trade name of Faith Financial Solutions LLC ("we," "us").</p>

      <h3>Information we collect</h3>
      <ul>
        <li>What you give us: your name, email address, phone number, the answers you choose on our forms (such as the state you live in, when you expect to retire and an approximate savings range) and anything you write in a message.</li>
        <li>What your browser sends: pages visited, approximate location based on IP address, device and browser type, and how you arrived at the site.</li>
      </ul>

      <h3>How we use it</h3>
      <ul>
        <li>To reply to you and schedule conversations.</li>
        <li>To provide information about insurance products, including annuities, when you have asked for it or agreed to be contacted.</li>
        <li>To keep records that insurance regulations require.</li>
        <li>To understand how the site is used and improve it.</li>
      </ul>

      <h3>Text messages</h3>
      <p>If you agree to receive text messages, we may text you about your inquiry and appointments. Message frequency varies. Message and data rates may apply. Reply STOP to stop receiving texts or HELP for help.</p>
      <p>We do not sell or share mobile phone numbers or text messaging consent with third parties or affiliates for their marketing purposes.</p>

      <h3>Who we share information with</h3>
      <ul>
        <li>Service providers that run our email, phone, scheduling, website and client records, and only so they can provide those services to us. Messages sent through the contact form are processed by Formspree, our form service.</li>
        <li>Insurance companies, when you decide to apply for a product.</li>
        <li>Regulators, courts or law enforcement, when the law requires it.</li>
      </ul>
      <p>We do not sell your personal information.</p>

      <h3>Cookies and advertising</h3>
      <p>This site may use cookies and similar tools, including advertising and measurement tools from Meta, to understand which pages and ads are useful. You can block cookies in your browser settings and adjust ad preferences in your Meta account.</p>

      <h3>How long we keep it</h3>
      <p>We keep information for as long as we need it for the purposes above and for as long as insurance record-keeping rules require.</p>

      <h3>Your choices</h3>
      <ul>
        <li>Unsubscribe from emails using the link in any email.</li>
        <li>Reply STOP to any text message.</li>
        <li>Ask us to update or delete your information by emailing <a href="mailto:%%EMAIL%%">%%EMAIL%%</a>. We will do so unless we are required to keep a record.</li>
      </ul>

      <h3>Children</h3>
      <p>This site is intended for adults. We do not knowingly collect information from anyone under 18.</p>

      <h3>Changes</h3>
      <p>If this policy changes, we will post the new version here with a new date.</p>

      <h3>Contact</h3>
      <p>Faith Financial Solutions LLC d/b/a Boring Retirement<br><a href="mailto:%%EMAIL%%">%%EMAIL%%</a></p>
    </div>
  </div>
</section>"""

DISCLOSURES = """<section class="navy page-hero">
  <div class="wrap stack">
    <h1>The fine print, in normal-size print.</h1>
    <p class="lede">Who we are, what we offer and how we're paid.</p>
  </div>
</section>

<section class="band">
  <div class="wrap doc">
    <p class="rail">Disclosures</p>
    <div class="stack prose">
      <h3>Who we are</h3>
      <p>Boring Retirement is a trade name of Faith Financial Solutions LLC, a Florida limited liability company. Insurance products are offered through James Caufield, licensed insurance agent, Florida License W872105, National Producer Number 20381285.</p>

      <h3>Insurance products only</h3>
      <p>Boring Retirement offers insurance products only, such as annuities and life insurance. Nothing on this site is investment, tax or legal advice. Please talk with a qualified professional about those questions.</p>

      <h3>About annuities</h3>
      <ul>
        <li>Annuities are long-term insurance contracts designed for retirement income. They are not bank deposits and are not insured by the FDIC or any government agency.</li>
        <li>Guarantees, if any, are based on the claims-paying ability of the issuing insurance company.</li>
        <li>Most annuities have surrender charges for withdrawals during the early years of the contract. Withdrawals may be taxable, and withdrawals before age 59½ may be subject to an additional federal tax penalty.</li>
        <li>Features, fees, limits and availability vary by product, insurance company and state. The contract is the final word on its terms.</li>
      </ul>

      <h3>How we're paid</h3>
      <p>If you buy an insurance product through James Caufield, the insurance company pays him a commission. Commissions differ from product to product, which creates a conflict of interest. You do not pay a fee for a conversation or a recommendation.</p>

      <h3>Educational content</h3>
      <p>The library, videos and other content from Boring Retirement are general education. They are not a recommendation to buy, sell or replace any product, and they do not take your personal situation into account.</p>

      <h3>No government affiliation</h3>
      <p>Boring Retirement is not affiliated with or endorsed by the Social Security Administration, Medicare or any other government agency.</p>

      <h3>Where we work</h3>
      <p>Insurance products are offered only in states where James Caufield is licensed and the products are approved for sale.</p>

      <h3>Contact</h3>
      <p>Questions about any of this are welcome at <a href="mailto:%%EMAIL%%">%%EMAIL%%</a>.</p>
    </div>
  </div>
</section>"""

NOTFOUND = """<section class="navy page-hero">
  <div class="wrap stack">
    <h1>That page isn't here.</h1>
    <p class="lede">A surprise. We try to avoid those.</p>
    <div class="btn-row"><a class="btn" href="index.html">Back to the home page</a></div>
  </div>
</section>"""

PAGES = [
    ("index.html", "Boring Retirement",
     "Nothing exciting happens here. A plain-English library and a small insurance practice built on one idea: the money part of retirement should be uneventful.",
     HOME, ""),
    ("library.html", "The Boring Library | Boring Retirement",
     "Short, plain explanations of the decisions that come with retiring: annuities, Social Security, pensions and required distributions.",
     LIBRARY, "library"),
    ("how-it-works.html", "How it works | Boring Retirement",
     "Assets by Purpose: every dollar gets a job before any product comes up. See the process, step by step.",
     HOW, "how"),
    ("about.html", "About James Caufield | Boring Retirement",
     "James Caufield is a licensed Florida insurance agent who thinks retirement income should be the dullest thing you own.",
     ABOUT, "about"),
    ("contact.html", "Contact | Boring Retirement",
     "Start a straight conversation about retirement income with James Caufield, licensed insurance agent in Florida.",
     CONTACT, "contact"),
    ("privacy.html", "Privacy policy | Boring Retirement",
     "What Boring Retirement collects, how it is used and your choices.", PRIVACY, ""),
    ("disclosures.html", "Disclosures | Boring Retirement",
     "Licensing, insurance-only scope, annuity disclosures and how Boring Retirement is paid.", DISCLOSURES, ""),
    ("404.html", "Page not found | Boring Retirement", "Page not found.", NOTFOUND, ""),
]


def render(name, title, desc, body, current):
    html = LAYOUT
    cur = ' aria-current="page"'
    for key in ("library", "how", "about", "contact"):
        html = html.replace(f"%%CUR_{key.upper()}%%", cur if current == key else "")
    body = body.replace("%%CTA%%", CTA).replace("%%CATALOG%%", CATALOG).replace("%%JOBS%%", JOBS_TABLE).replace("%%GAUGE%%", GAUGE)
    html = html.replace("%%BODY%%", body)
    html = html.replace("%%SEARCH%%", SEARCH if (PREVIEW and name == "index.html") else "")
    html = html.replace("%%TITLE%%", title).replace("%%DESC%%", desc.replace('"', "&quot;"))
    html = html.replace("%%CANON%%", BASE + ("" if name == "index.html" else name))
    return html.replace("%%EMAIL%%", EMAIL)


for page in PAGES:
    (OUT / page[0]).write_text(render(*page), encoding="utf-8")
    print("wrote", page[0])

(OUT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://boringretirement.com/sitemap.xml\n")
urls = "".join(f"  <url><loc>{BASE}{'' if p[0] == 'index.html' else p[0]}</loc></url>\n" for p in PAGES if p[0] != "404.html")
(OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
