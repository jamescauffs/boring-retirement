"""Builds the Boring Retirement site into ../docs (or ../site in a draft copy). Usage: python3 build.py [--preview]"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
# The hosted copy lives in docs/ (GitHub Pages); the working draft uses site/.
OUT = HERE.parent / ("docs" if (HERE.parent / "docs").exists() else "site")
PREVIEW = "--preview" in sys.argv
BASE = "https://boringretirement.com/"
EMAIL = "james@boringretirement.com"

# Reuse the library articles and legal text from the first build without running its writer.
_old_path = HERE / "legacy_content.py"
_old_src = _old_path.read_text(encoding="utf-8").split("\nPAGES = [")[0]
_old = {"__file__": str(_old_path), "__name__": "old_build"}
exec(compile(_old_src, str(_old_path), "exec"), _old)
ARTICLES = dict(_old["ARTICLES"])


def _inner_prose(body):
    start = body.index('<div class="stack prose">') + len('<div class="stack prose">')
    end = body.rindex("</div>\n  </div>\n</section>")
    return body[start:end].strip()


PRIVACY_TEXT = _inner_prose(_old["PRIVACY"])
DISCLOSURES_TEXT = _inner_prose(_old["DISCLOSURES"])

_before = "A lump sum has to be managed for decades. Be honest about whether you want that job."
assert _before in ARTICLES["pension-or-lump-sum"]
ARTICLES["pension-or-lump-sum"] = ARTICLES["pension-or-lump-sum"].replace(
    _before, "A lump sum has to last for decades. Be honest about whether you want the job of making it last."
)

SEARCH = (
    '<meta name="claude:search" content="Second draft design of the Boring Retirement website, an insurance-only '
    "retirement income brand with a deadpan voice. The home page opens with a field of 360 dots, one per month of a "
    "thirty-year retirement, that reports nothing happened. Other pages: a library of short retirement explainers, "
    'how it works, about, contact, privacy policy and disclosures. Navy and cream with large serif headlines.">\n'
)

LAYOUT = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%%TITLE%%</title>
%%SEARCH%%<meta name="description" content="%%DESC%%">
<link rel="canonical" href="%%CANON%%">
%%ROBOTS%%%%LD%%<meta property="og:type" content="website">
<meta property="og:title" content="%%TITLE%%">
<meta property="og:description" content="%%DESC%%">
<meta property="og:image" content="https://boringretirement.com/assets/img/share.jpg">
<meta name="theme-color" content="#132238">
<link rel="icon" href="favicon.ico?v=2" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="assets/img/favicon-32.png?v=2">
<link rel="icon" type="image/png" sizes="192x192" href="assets/img/icon-192.png?v=2">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png?v=2">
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
      <a href="library.html"%%CUR_LIBRARY%%>Library</a>
      <a href="how-it-works.html"%%CUR_HOW%%>How it works</a>
      <a href="about.html"%%CUR_ABOUT%%>About</a>
      <a href="contact.html"%%CUR_CONTACT%%>Contact</a>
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
        <img class="footer-logo" src="assets/img/logo-horizontal-cream.png" alt="Boring Retirement. Boring on purpose." width="960" height="243" loading="lazy">
      </div>
      <div>
        <h2>Site</h2>
        <ul>
          <li><a href="library.html">Library</a></li>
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
          <li>Orlando, Florida</li>
        </ul>
      </div>
    </div>
    <div class="disclosure">
      <p>Boring Retirement is a trade name of Faith Financial Solutions LLC. James Caufield, licensed insurance agent. Florida License W872105 · NPN 20381285. Insurance products only. Not investment, tax, or legal advice. Guarantees, if any, are based on the claims-paying ability of the issuing insurance company.</p>
      <p>Not affiliated with or endorsed by the Social Security Administration, Medicare or any government agency. The content on this site is educational and is not a recommendation to buy any product. By contacting us, you may be offered information about insurance products, including annuities.</p>
      <p>© 2026 Boring Retirement. All rights reserved.</p>
    </div>
    <p class="left-boring">This page intentionally left boring.</p>
  </div>
</footer>
<script src="assets/js/site.js"></script>
</body>
</html>
"""

CTA = """<section class="band navy cta">
  <div class="wrap">
    <h2 class="head wide">Have the least exciting conversation of your year.</h2>
    <p class="lede">If you're within ten years of retiring, or already there, tell me a little about your situation. I'll ask questions, answer yours and tell you whether insurance has any place in it. No pressure.</p>
    <div class="actions"><a class="btn" href="contact.html">Start a conversation</a></div>
    <p class="fine">Not on this website: a countdown timer, a couple on a sailboat, the word "secret" or a pop-up asking for your email.</p>
  </div>
</section>"""

LIBRARY_ITEMS = [item for item in _old["LIBRARY_ITEMS"] if item[0] != "order-of-years"]
SHELF_NOTE = {"Taxes, education only": "Taxes"}


def shelf(items):
    rows = "".join(
        f'  <li><a href="library.html#{i}"><span class="t">{t}</span>'
        f'<span class="m">{SHELF_NOTE.get(s, s)}, {m}</span></a></li>\n'
        for i, t, s, m in items
    )
    return '<ul class="shelf">\n' + rows + "</ul>"


JOBS_TABLE = """<figure>
  <div class="table-scroll">
  <table class="jobs">
    <thead><tr><th scope="col">The job</th><th scope="col">What it's for</th><th scope="col">Is insurance the tool?</th></tr></thead>
    <tbody>
""" + "".join(
    f'      <tr><th scope="row">{j}</th><td>{d}</td><td class="{c}">{a}</td></tr>\n' for j, d, c, a in _old["JOBS_ROWS"]
) + """    </tbody>
  </table>
  </div>
  <figcaption class="cap">Assets by Purpose. Each job gets its own money. Insurance suits some jobs and not others.</figcaption>
</figure>"""

MONTH_DOTS = "".join(f'<i style="--c:{c}"></i>' for _ in range(12) for c in range(30))

COMPARE_ROWS = [
    ("Every month starts with a guess.", "Income for the bills shows up on schedule."),
    ("You do arithmetic at two in the morning.", "You sleep."),
    ("The whole arrangement lives in one person's head.", "It's written down, and your spouse has read it."),
    ("Tax season brings a number nobody predicted.", "You saw the number coming."),
    ("A stranger with a steak dinner has an idea for you.", "You already know which questions to ask."),
]
COMPARE = """<table class="compare">
      <thead><tr><th scope="col">The exciting version</th><th scope="col">The boring version</th></tr></thead>
      <tbody>
""" + "".join(
    f'        <tr><td class="was" data-label="Exciting"><span>{a}</span></td><td class="is" data-label="Boring"><span>{b}</span></td></tr>\n'
    for a, b in COMPARE_ROWS
) + """      </tbody>
    </table>"""

HOME = """<section class="navy hero">
  <div class="wrap">
    <div class="hero-top">
      <div>
        <h1>Nothing exciting happens here.</h1>
        <p class="lede">I help people near retirement settle the money part: the income, the taxes and the one-time decisions. Then it can be boring, and the rest of your life doesn't have to be.</p>
        <div class="actions">
          <a class="btn" href="contact.html">Start a conversation</a>
          <a class="text-link" href="library.html">Read the library</a>
        </div>
        <p class="who"><img src="assets/img/james-caufield.jpg" alt="" width="900" height="900"><span><strong>James Caufield, TPCP®</strong>Orlando, Florida</span></p>
      </div>
      <form class="gap-card" id="gap-form">
        <h2>What's your monthly gap?</h2>
        <p class="gap-intro">Monthly essentials, minus the monthly income that already arrives on its own.</p>
        <div class="field">
          <label for="essentials">Monthly essentials</label>
          <div class="money"><input id="essentials" name="essentials" type="text" inputmode="numeric" value="6,500" autocomplete="off"></div>
        </div>
        <div class="field-pair">
          <div class="field">
            <label for="social">Social Security</label>
            <div class="money"><input id="social" name="social" type="text" inputmode="numeric" value="3,800" autocomplete="off"></div>
          </div>
          <div class="field">
            <label for="pension">Pension or other</label>
            <div class="money"><input id="pension" name="pension" type="text" inputmode="numeric" value="0" autocomplete="off"></div>
          </div>
        </div>
        <div class="gap-result" aria-live="polite">
          <p class="gap-label">Your monthly gap</p>
          <p class="gap-big" id="gap-month">$2,700</p>
          <p class="gap-year" id="gap-year">About $32,400 a year.</p>
          <p class="gap-life" id="gap-life">Over 360 months of retirement: about $972,000.</p>
        </div>
        <a class="btn" href="contact.html">Talk through my number</a>
        <p class="fine">Example figures. Change them to your own. This is arithmetic, not a recommendation, and nothing you type is saved or sent.</p>
      </form>
    </div>
    <div class="months" id="months" role="group" aria-label="A thirty-year retirement shown as 360 months">
      <p class="months-lead" id="months-lead" aria-live="polite">Thirty years is 360 months. Your <strong>$2,700</strong> gap comes due in every one of them.</p>
      <div class="months-grid" id="months-grid" aria-hidden="true">%%DOTS%%<span class="months-cursor" id="months-cursor"></span></div>
      <div class="months-axis" aria-hidden="true"><span>Year 1</span><span>Year 30</span></div>
      <div class="months-foot">
        <p class="months-readout" id="months-readout" aria-live="polite">Each dot is one month. The aim is for every one of them to be uneventful.</p>
        <button class="btn quiet" type="button" id="months-btn">Check a month at random</button>
      </div>
      <p class="fine">Simple arithmetic with no inflation. An illustration, not a forecast.</p>
    </div>
  </div>
</section>

<section class="band" id="why">
  <div class="wrap">
    <div class="story">
      <h2 class="story-head">Exciting is a terrible quality in a paycheck.</h2>
      <div class="story-body">
        <p class="lede">For forty years, money showed up every two weeks. Retirement takes the paycheck away and hands you <mark>a pile of savings and a list of decisions</mark>.</p>
        <p>Most people at that moment don't want more. They want:</p>
        <ul class="marks large">
          <li>To stop doing arithmetic at two in the morning.</li>
          <li>To know the bills are handled and a spouse would be all right.</li>
          <li>To get through tax season without a surprise.</li>
        </ul>
        <p>That feeling has a name, and <mark>its name is boring</mark>. It's what's left when the money part works.</p>
      </div>
    </div>
    <div class="swap">
    %%COMPARE%%
    </div>
  </div>
</section>

<section class="navy statement-band">
  <div class="wrap">
    <p class="statement" aria-label="Boring is what lets the rest of your life be interesting."><span style="--i:0">Boring</span> <span style="--i:1">is</span> <span style="--i:2">what</span> <span style="--i:3">lets</span> <span style="--i:4">the</span> <span style="--i:5">rest</span> <span style="--i:6">of</span> <span style="--i:7">your</span> <span style="--i:8">life</span> <span style="--i:9">be</span> <span style="--i:10">interesting.</span></p>
  </div>
</section>

<section class="band" id="what">
  <div class="wrap">
    <h2 class="head wide">Three parts of the money, settled one at a time</h2>
    <div class="parts">
      <div class="part">
        <h3><svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><rect x="8" y="14" width="48" height="40" rx="6"/><path d="M8 26h48M20 8v12M44 8v12"/><path class="g" d="M20 38h8M36 38h8M20 46h8"/></svg>The income</h3>
        <div class="body">
          <p>What pays the bills once the paycheck stops. Every dollar gets one job.</p>
          <p><a href="how-it-works.html">How it works</a></p>
        </div>
      </div>
      <div class="part">
        <h3><svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><path d="M16 6h32v52l-8-5-8 5-8-5-8 5z"/><path d="M24 20h16M24 30h16"/><path class="g" d="M24 42l16-8M26 34h.01M38 42h.01"/></svg>The taxes</h3>
        <div class="body">
          <p>What each income decision is likely to do to your tax return, worked out before you make it.</p>
          <p><a href="#taxes">The tax part</a></p>
        </div>
      </div>
      <div class="part">
        <h3><svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><path d="M32 6v52M22 58h20"/><path d="M32 14h20l6 7-6 7H32z"/><path class="g" d="M32 34H12l-6 7 6 7h20z"/></svg>The decisions</h3>
        <div class="body">
          <p>When to claim Social Security, which pension option to take, what a surviving spouse would live on.</p>
          <p><a href="library.html">The library</a></p>
        </div>
      </div>
    </div>
    <div class="callout">
      <h3>Where insurance comes in</h3>
      <p>Part of your income can be set by an insurance contract. I'll say when that's the right tool and when it isn't. If you buy through me, the insurance company pays me a commission.</p>
      <p><a href="how-it-works.html#insurance">How I decide</a></p>
    </div>
  </div>
</section>

<section class="band navy" id="taxes">
  <div class="wrap split">
    <div>
      <h2 class="head">Most retirement surprises arrive at tax time.</h2>
      <p class="lede">Income decisions and tax decisions are the same decisions. People usually find that out a year late.</p>
      <div class="leaf-stage" aria-hidden="true"><div class="leaf"><span class="leaf-top">April</span><span class="leaf-day">15</span><span class="leaf-note">Already on the calendar.</span></div></div>
    </div>
    <div class="prose">
      <ul class="marks large">
        <li>When you claim Social Security changes how much of it is taxed.</li>
        <li>One large withdrawal can raise your Medicare premium two years later.</li>
        <li>Required distributions begin in your seventies whether you need the money or not.</li>
      </ul>
      <h3>What the TPCP® means</h3>
      <p>I hold the Tax Planning Certified Professional designation from The American College of Financial Services. Anything I recommend comes with a plain account of what it is likely to do to your tax return.</p>
      <p class="fine">This is education, not tax advice. Review any estimate with your CPA.</p>
      <p><a href="library.html#rmds">Read the tax pieces in the library</a></p>
    </div>
  </div>
</section>

<section class="band" id="rules">
  <div class="wrap">
    <h2 class="head">Seven rules for staying boring</h2>
    <ul class="rules">
      <li><h3>Income should be dull.</h3><p>A paycheck is supposed to be predictable. So is whatever replaces it.</p></li>
      <li><h3>Excitement belongs in your life, not your paycheck.</h3><p>Take the trip. Spoil the grandkids. Let the money be the quiet part.</p></li>
      <li><h3>If you can't explain it in two sentences, don't buy it.</h3><p>That applies to everything I offer too.</p></li>
      <li><h3>The truth shouldn't need a free dinner.</h3><p>When the steak is free, something else is for sale.</p></li>
      <li><h3>"Do nothing" is a real answer.</h3><p>Sometimes what you already have is fine. You should hear that from people in my business more often.</p></li>
      <li><h3>Read the contract. Then read it again.</h3><p>The brochure is marketing. The contract is the product.</p></li>
      <li><h3>Decide on your own schedule.</h3><p>A sound decision is still sound next month.</p></li>
    </ul>
  </div>
</section>

<section class="band tight-top" id="library">
  <div class="wrap">
    <h2 class="head">The library</h2>
    <p class="lede under-lede">Short, plain explanations of the decisions that come with retiring. Free to read. No email required.</p>
    %%SHELF_HOME%%
    <p class="after"><a href="library.html">Browse the whole library</a></p>
  </div>
</section>

<section class="band tight-top" id="about">
  <div class="wrap about">
    <img class="portrait" src="assets/img/james-caufield.jpg" alt="James Caufield" width="900" height="900" loading="lazy">
    <div class="prose">
      <h2>I'm James. I do the boring part.</h2>
      <p>I'm a husband and a father of two in Orlando, Florida. I explain first, recommend second, and tell you when the answer is nothing.</p>
      <p><a href="about.html">More about me</a></p>
    </div>
  </div>
</section>

%%CTA%%"""

ABOUT = """<section class="navy page-hero">
  <div class="wrap">
    <h1>I'm James. I do the boring part.</h1>
    <p class="lede">Husband, father of two, and a firm believer that retirement income should be the dullest thing you own.</p>
  </div>
</section>

<section class="band">
  <div class="wrap about">
    <img class="portrait" src="assets/img/james-caufield.jpg" alt="James Caufield" width="900" height="900">
    <div class="prose">
      <p class="lede">I got my insurance license thinking it was my way into the world of finance.</p>
      <p>What I found at first was a corner of the industry built on recruiting and selling to anyone who would listen. It was transactional, and it wasn't what I had pictured. For years I stayed licensed but kept one foot out, writing a little business while I built a career in sales.</p>
      <p>What pulled me back was retirement. I got the chance to work alongside people helping families with some of the biggest money decisions of their lives: how to protect what they had spent decades saving, and how to turn it into income. For the first time I could see the difference the work made for a real family, and I went all in.</p>
      <p>The more people I met, the more I noticed a pattern. Good, hardworking people were walking into retirement anxious, unsure whether their savings would last. Many had been handed a product when what they needed was a clear strategy and someone willing to explain it.</p>
      <p>That is why I work the way I do, and why I started writing things down in the <a href="library.html">library</a>. Decisions this big deserve honesty, patience and full transparency about how everything works, including how I'm paid.</p>
      <p>I'm a husband and a father of two. More than anything, I want my kids to grow up watching their dad do the right thing, especially when it would be easier not to.</p>
    </div>
  </div>
</section>

<section class="band navy">
  <div class="wrap split">
    <h2 class="head">Why I went and got a tax credential</h2>
    <div class="prose">
      <p>Almost everyone I talk to who is close to retiring brings up taxes: what required distributions will look like, how much of Social Security gets taxed, what a withdrawal does to a Medicare premium, what happens if the rules change.</p>
      <p>So I earned the Tax Planning Certified Professional (TPCP®) designation from The American College of Financial Services. It takes three courses with proctored exams, and continuing education to keep.</p>
      <p>It doesn't make me your tax preparer. It means I can show you what an income decision is likely to do to your return before you make it, and talk with your CPA in their language.</p>
      <p class="fine">This is education, not tax advice. Review any estimate with your CPA.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap split">
    <h2 class="head">By commission, and I'll tell you so first.</h2>
    <div class="prose">
      <p>I'm a licensed insurance agent. If you buy an annuity or a life insurance policy through me, the insurance company pays me a commission. You don't pay me a fee.</p>
      <p>Commissions differ from product to product, which is a conflict of interest you should know about. It's also why I put what I'd recommend, and why, in writing before you decide anything.</p>
    </div>
  </div>
</section>

<section class="band tight-top">
  <div class="wrap split">
    <h2 class="head">The plain facts</h2>
    <ul class="marks">
      <li>Licensed life and annuity agent. Florida License W872105, NPN 20381285.</li>
      <li>Tax Planning Certified Professional (TPCP®), The American College of Financial Services.</li>
      <li>More than 100 insurance clients served.</li>
      <li>Independent. I work with a range of insurance companies, not one.</li>
      <li>Based in Orlando, Florida.</li>
    </ul>
  </div>
</section>

%%CTA%%"""

HOW = """<section class="navy page-hero">
  <div class="wrap">
    <h1>Every dollar deserves a job.</h1>
    <p class="lede">I call the method Assets by Purpose. Asking one pile of money to pay the bills, last thirty years and cover a health surprise all at once is how people end up anxious. So each part of your savings gets one job.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <h2 class="head">Five jobs your money has in retirement</h2>
    <div class="prose">
      <p>Naming the jobs is the first step, and it usually takes one conversation. Only then does it make sense to ask which tool suits each one.</p>
    </div>
    %%JOBS%%
  </div>
</section>

<section class="band tight-top" id="insurance">
  <div class="wrap">
    <h2 class="head wide">Annuities have a terrible reputation. Most of it is deserved.</h2>
    <div class="prose">
      <p class="lede">Some are worth it. Most aren't. Here is the short version of how I sort them.</p>
      <p>Most of what I recommend covers the first job, paying the bills: a base of income for essential expenses, with terms defined in the contract. Sometimes the right amount of insurance is none. If Social Security and a pension already cover your essentials, I'll tell you that and we can both get on with our day.</p>
    </div>
    <div class="pair">
      <div>
        <h3>It can fit when</h3>
        <ul class="marks">
          <li>Your essential bills are bigger than Social Security and any pension will cover.</li>
          <li>You want part of your income defined by a contract.</li>
          <li>You can leave that money alone for years.</li>
          <li>You have read the terms, including the fees and surrender charges, and they make sense to you.</li>
        </ul>
      </div>
      <div>
        <h3>It usually doesn't when</h3>
        <ul class="marks">
          <li>You may need the money soon. Most annuities charge for early withdrawals.</li>
          <li>Your essentials are already covered.</li>
          <li>It would take most of your savings.</li>
          <li>Nobody can explain what it does in two sentences.</li>
        </ul>
      </div>
    </div>
    <div class="sub">
      <h3>Walk away if it comes with any of these</h3>
      <dl class="cautions">
        <div><dt>A deadline</dt><dd>"Decide by Friday" is a sales tactic. A sound product is still sound next month.</dd></div>
        <div><dt>A free meal</dt><dd>Someone paid for the steak, and they expect a return on it.</dd></div>
        <div><dt>A shrug</dt><dd>If the person selling it can't say what it costs or how they're paid, stop there.</dd></div>
      </dl>
    </div>
  </div>
</section>

<section class="band navy">
  <div class="wrap split">
    <h2 class="head">Taxes come up every time.</h2>
    <div class="prose">
      <p>Income decisions change your tax return: required withdrawals from retirement accounts, Medicare premiums and how much of your Social Security is taxed.</p>
      <p>As a Tax Planning Certified Professional (TPCP®), I work out what a recommendation is likely to do to your taxes before you decide, and I write down the questions worth taking to your CPA.</p>
      <p class="fine">This is education, not tax advice. Review any estimate with your CPA.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <h2 class="head">Four conversations. No deadline.</h2>
    <p class="soft under-head">About a month, at your pace.</p>
    <ol class="steps">
      <li><div><h3>Discovery</h3><p>I ask about your household, your income sources, what your essentials cost and what worries you. Rough numbers are fine. No statements needed.</p></div></li>
      <li><div><h3>My recommendation</h3><p>I show you what I'd do and why, in writing: what it costs, how I'm paid, what it does to your taxes and what the contract says.</p></div></li>
      <li><div><h3>Your questions</h3><p>You take it home, read it and poke holes in it. Bring your spouse, your CPA or your most skeptical friend.</p></div></li>
      <li><div><h3>Your decision</h3><p>Yes, no or not now. If it's yes, I handle the paperwork and stay in touch while everything is set up.</p></div></li>
    </ol>
  </div>
</section>

%%CTA%%"""

LIBRARY = """<section class="navy page-hero">
  <div class="wrap">
    <h1>The Boring Library</h1>
    <p class="lede">Short explanations of the decisions that come with retiring. Free to read, no email required and no quiz at the end.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <h2 class="head">On the shelves</h2>
    %%SHELF_ALL%%
  </div>
</section>

<div class="wrap">
""" + "".join(
    f"""<article class="article" id="{i}">
  <h2>{t}</h2>
  <p class="meta">{SHELF_NOTE.get(s, s)}, {m.replace(' min', '-minute read')}</p>
  <div class="prose">
    {ARTICLES[i]}
  </div>
</article>
""" for i, t, s, m in LIBRARY_ITEMS
) + """</div>

<section class="band tight-top">
  <div class="wrap">
    <div class="callout">
      <p>Everything here is general education. It is not a recommendation to buy, sell or replace anything. Take tax questions to your CPA.</p>
      <p>If you'd like a topic covered, write to <a href="mailto:%%EMAIL%%">%%EMAIL%%</a>.</p>
    </div>
  </div>
</section>

%%CTA%%"""

CONTACT = """<section class="navy page-hero">
  <div class="wrap">
    <h1>Have the least exciting conversation of your year.</h1>
    <p class="lede">Tell me a little about your situation and I'll reply within one business day. No pitch.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <p class="soft lead-in">We talk by phone or video, wherever you are.</p>
    <form class="form" id="contact-form" action="https://formspree.io/f/mzegvkdk" method="POST" data-endpoint="https://formspree.io/f/mzegvkdk">
      <input type="hidden" name="_subject" value="New message from boringretirement.com">
      <p class="hp" aria-hidden="true"><label for="hp-field">Leave this box empty</label><input type="text" id="hp-field" name="_gotcha" tabindex="-1" autocomplete="off"></p>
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
          <label for="state">Which state do you live in?</label>
          <select id="state" name="state" autocomplete="address-level1" required>
            <option value="">Choose one</option>
            <option>Alabama</option>
            <option>Alaska</option>
            <option>Arizona</option>
            <option>Arkansas</option>
            <option>California</option>
            <option>Colorado</option>
            <option>Connecticut</option>
            <option>Delaware</option>
            <option>District of Columbia</option>
            <option>Florida</option>
            <option>Georgia</option>
            <option>Hawaii</option>
            <option>Idaho</option>
            <option>Illinois</option>
            <option>Indiana</option>
            <option>Iowa</option>
            <option>Kansas</option>
            <option>Kentucky</option>
            <option>Louisiana</option>
            <option>Maine</option>
            <option>Maryland</option>
            <option>Massachusetts</option>
            <option>Michigan</option>
            <option>Minnesota</option>
            <option>Mississippi</option>
            <option>Missouri</option>
            <option>Montana</option>
            <option>Nebraska</option>
            <option>Nevada</option>
            <option>New Hampshire</option>
            <option>New Jersey</option>
            <option>New Mexico</option>
            <option>New York</option>
            <option>North Carolina</option>
            <option>North Dakota</option>
            <option>Ohio</option>
            <option>Oklahoma</option>
            <option>Oregon</option>
            <option>Pennsylvania</option>
            <option>Rhode Island</option>
            <option>South Carolina</option>
            <option>South Dakota</option>
            <option>Tennessee</option>
            <option>Texas</option>
            <option>Utah</option>
            <option>Vermont</option>
            <option>Virginia</option>
            <option>Washington</option>
            <option>West Virginia</option>
            <option>Wisconsin</option>
            <option>Wyoming</option>
          </select>
        </div>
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
      </div>
      <div class="field-row">
        <div class="field">
          <label for="savings">How much have you saved for retirement?</label>
          <select id="savings" name="savings">
            <option value="">Choose one</option>
            <option>Under $500,000</option>
            <option>$500,000 to $1 million</option>
            <option>$1 million to $2 million</option>
            <option>$2 million to $5 million</option>
            <option>More than $5 million</option>
            <option>I'd rather not say</option>
          </select>
        </div>
      </div>
      <div class="field">
        <label for="message">What would you like to talk about? <span class="optional">(optional)</span></label>
        <textarea id="message" name="message"></textarea>
      </div>
      <div class="consent">
        <input type="checkbox" id="consent" name="calls_texts_consent" value="AGREED (box ticked): I agree that James Caufield of Boring Retirement may call or text me about insurance products, including annuities, at the number I provided, including calls or texts placed with automated technology. Consent is not a condition of any purchase. Message and data rates may apply. Reply STOP to opt out of texts. See the privacy policy.">
        <label for="consent"><span class="optional">Optional.</span> I agree that James Caufield of Boring Retirement may call or text me about insurance products, including annuities, at the number I provided, including calls or texts placed with automated technology. Consent is not a condition of any purchase. Message and data rates may apply. Reply STOP to opt out of texts. See the <a href="privacy.html">privacy policy</a>.</label>
      </div>
      <p class="send-note">Sending this asks James Caufield of Boring Retirement to reply by email about insurance products, including annuities.</p>
      <div><button class="btn" type="submit">Send my message</button></div>
      <p class="form-note" id="form-note" role="status" tabindex="-1" hidden></p>
    </form>
  </div>
</section>

<section class="band tight-top">
  <div class="wrap">
    <div class="prose">
      <h2 class="small-head">Or use email</h2>
      <p>Write to me directly at <a href="mailto:%%EMAIL%%">%%EMAIL%%</a>.</p>
      <p class="fine">Please don't send account statements or account numbers. Rough figures are all I need to start.</p>
    </div>
  </div>
</section>"""

PRIVACY = """<section class="navy page-hero">
  <div class="wrap">
    <h1>What we collect and what we do with it.</h1>
    <p class="lede">The privacy policy for boringretirement.com. Last updated December 2026.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="prose">
      %%PRIVACY_TEXT%%
    </div>
  </div>
</section>"""

DISCLOSURES = """<section class="navy page-hero">
  <div class="wrap">
    <h1>The fine print, in normal-size print.</h1>
    <p class="lede">Who we are, what we offer and how we're paid.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="prose">
      %%DISCLOSURES_TEXT%%
    </div>
  </div>
</section>"""

NOTFOUND = """<section class="navy page-hero">
  <div class="wrap">
    <h1>That page isn't here.</h1>
    <p class="lede">A surprise. We try to avoid those.</p>
    <div class="actions"><a class="btn" href="index.html">Back to the home page</a></div>
  </div>
</section>"""

exec(compile((HERE / "inner.py").read_text(encoding="utf-8"), "inner.py", "exec"))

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
     "James Caufield thinks retirement income should be the dullest thing you own. His story, his tax credential and how he is paid.",
     ABOUT, "about"),
    ("contact.html", "Contact | Boring Retirement",
     "Start a plain conversation about retirement income with James Caufield.",
     CONTACT, "contact"),
    ("privacy.html", "Privacy policy | Boring Retirement",
     "What Boring Retirement collects, how it is used and your choices.", PRIVACY, ""),
    ("disclosures.html", "Disclosures | Boring Retirement",
     "Licensing, insurance-only scope, annuity disclosures and how Boring Retirement is paid.", DISCLOSURES, ""),
    ("404.html", "Page not found | Boring Retirement", "Page not found.", NOTFOUND, ""),
]


import json as _json

_ORG = BASE + "#org"
_JAMES = BASE + "about.html#james"
_PLACE = {"@type": "PostalAddress", "addressLocality": "Orlando", "addressRegion": "FL", "addressCountry": "US"}
STRUCTURED = {
    "@context": "https://schema.org",
    "@graph": [
        {"@type": "WebSite", "@id": BASE + "#website", "url": BASE, "name": "Boring Retirement",
         "publisher": {"@id": _ORG}},
        {"@type": "Organization", "@id": _ORG, "name": "Boring Retirement",
         "legalName": "Faith Financial Solutions LLC", "url": BASE,
         "logo": BASE + "assets/img/icon-192.png", "address": _PLACE,
         "founder": {"@id": _JAMES},
         "sameAs": ["https://www.facebook.com/Boringretirement/"]},
        {"@type": "Person", "@id": _JAMES, "name": "James Caufield", "url": BASE + "about.html",
         "image": BASE + "assets/img/james-caufield.jpg", "jobTitle": "Owner",
         "worksFor": {"@id": _ORG}, "address": _PLACE},
    ],
}
LD_TAG = '<script type="application/ld+json">' + _json.dumps(STRUCTURED, separators=(",", ":")) + "</script>\n"


def render(name, title, desc, body, current):
    html = LAYOUT
    cur = ' aria-current="page"'
    for key in ("library", "how", "about", "contact"):
        html = html.replace(f"%%CUR_{key.upper()}%%", cur if current == key else "")
    body = (
        body.replace("%%CTA%%", CTA)
        .replace("%%SHELF_HOME%%", shelf(LIBRARY_ITEMS[:4]))
        .replace("%%SHELF_ALL%%", shelf(LIBRARY_ITEMS))
        .replace("%%JOBS%%", JOBS_TABLE)
        .replace("%%DOTS%%", MONTH_DOTS)
        .replace("%%COMPARE%%", COMPARE)
        .replace("%%PRIVACY_TEXT%%", PRIVACY_TEXT)
        .replace("%%DISCLOSURES_TEXT%%", DISCLOSURES_TEXT)
    )
    html = html.replace("%%BODY%%", body)
    html = html.replace("%%SEARCH%%", SEARCH if (PREVIEW and name == "index.html") else "")
    html = html.replace("%%LD%%", LD_TAG if name in ("index.html", "about.html") else "")
    html = html.replace("%%ROBOTS%%", '<meta name="robots" content="noindex">\n' if name == "404.html" else "")
    html = html.replace("%%TITLE%%", title).replace("%%DESC%%", desc.replace('"', "&quot;"))
    html = html.replace("%%CANON%%", BASE + ("" if name == "index.html" else name))
    html = html.replace("%%EMAIL%%", EMAIL)
    assert "%%" not in html, f"unresolved placeholder in {name}"
    return html


for page in PAGES:
    (OUT / page[0]).write_text(render(*page), encoding="utf-8")
    print("wrote", page[0])

css = (HERE / "site.base.css").read_text(encoding="utf-8")
(OUT / "assets" / "css" / "site.css").write_text(css, encoding="utf-8")

(OUT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://boringretirement.com/sitemap.xml\n")
urls = "".join(f"  <url><loc>{BASE}{'' if p[0] == 'index.html' else p[0]}</loc></url>\n" for p in PAGES if p[0] != "404.html")
(OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
