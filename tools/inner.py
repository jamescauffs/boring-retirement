# Inner pages for version B, in the same visual language as the home page.
# Executed inside build.py, after the shared pieces are defined and before PAGES.

ABOUT = """<section class="navy page-hero">
  <div class="wrap hero-top">
    <div>
      <h1>I'm James. I do the boring part.</h1>
      <p class="lede">Husband, father of two, and a firm believer that retirement income should be the dullest thing you own.</p>
      <div class="actions"><a class="btn" href="contact.html">Start a conversation</a></div>
    </div>
    <figure class="hero-portrait" id="tilt">
      <div class="card"><img src="assets/img/james-caufield.jpg" alt="James Caufield" width="900" height="900"></div>
      <figcaption><strong>James Caufield, TPCP®</strong>Orlando, Florida</figcaption>
    </figure>
  </div>
</section>

<section class="band">
  <div class="wrap story">
    <h2 class="story-head">How I got here</h2>
    <div class="story-body">
      <p class="lede">I got my insurance license thinking it was my way into the world of finance.</p>
      <p>What I found at first was a corner of the industry built on recruiting and selling to anyone who would listen. It was transactional, and it wasn't what I had pictured. For years I stayed licensed but kept one foot out, writing a little business while I built a career in sales.</p>
      <p>What pulled me back was retirement. I got the chance to work alongside people helping families with some of the biggest money decisions of their lives: how to protect what they had spent decades saving, and how to turn it into income. For the first time I could see <mark>the difference the work made for a real family</mark>, and I went all in.</p>
      <p>The more people I met, the more I noticed a pattern. Good, hardworking people were walking into retirement anxious, unsure whether their savings would last. Many had been handed a product when what they needed was <mark>a clear strategy and someone willing to explain it</mark>.</p>
      <p>That is why I work the way I do, and why I started writing things down in the <a href="library.html">library</a>. Decisions this big deserve honesty, patience and full transparency about how everything works, including how I'm paid.</p>
    </div>
  </div>
  <div class="wrap">
    <figure class="family">
      <img src="assets/img/james-family.jpg" alt="James with his wife and their two children" width="1040" height="1300" loading="lazy">
      <figcaption>I'm a husband and a father of two. More than anything, I want my kids to grow up watching their dad do the right thing, especially when it would be easier not to.</figcaption>
    </figure>
  </div>
</section>

<section class="band navy">
  <div class="wrap split">
    <div>
      <h2 class="head">Why I went and got a tax credential</h2>
      <div class="leaf-stage" aria-hidden="true"><div class="leaf"><span class="leaf-top">April</span><span class="leaf-day">15</span><span class="leaf-note">Already on the calendar.</span></div></div>
    </div>
    <div class="prose">
      <p>Almost everyone I talk to who is close to retiring brings up taxes: what required distributions will look like, how much of Social Security gets taxed, what a withdrawal does to a Medicare premium, what happens if the rules change.</p>
      <p>So I earned the Tax Planning Certified Professional (TPCP®) designation from The American College of Financial Services. It takes three courses with proctored exams, and continuing education to keep.</p>
      <p>It doesn't make me your tax preparer. It means I can show you what an income decision is likely to do to your return before you make it, and talk with your CPA in their language.</p>
      <p class="fine">This is education, not tax advice. Review any estimate with your CPA.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap story">
    <h2 class="story-head">By commission, and I'll tell you so first.</h2>
    <div class="story-body">
      <p class="lede">I'm a licensed insurance agent. If you buy an annuity or a life insurance policy through me, the insurance company pays me a commission. You don't pay me a fee.</p>
      <div class="callout">
        <p>Commissions differ from product to product, which is a conflict of interest you should know about. It's also why I put what I'd recommend, and why, in writing before you decide anything.</p>
      </div>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="swap">
      <h2>The plain facts</h2>
      <ul class="marks large">
        <li>Licensed life and annuity agent. Florida License W872105, NPN 20381285.</li>
        <li>Tax Planning Certified Professional (TPCP®), The American College of Financial Services.</li>
        <li>More than 100 insurance clients served.</li>
        <li>Independent. I work with a range of insurance companies, not one.</li>
        <li>Based in Orlando, Florida.</li>
      </ul>
    </div>
  </div>
</section>

%%CTA%%"""

HOW = """<section class="navy page-hero">
  <div class="wrap hero-top">
    <div>
      <h1>Every dollar deserves a job.</h1>
      <p class="lede">I call the method Assets by Purpose. One pile of money can't pay the bills, last thirty years and cover a health surprise all at once. So each part of your savings gets one job.</p>
    </div>
    <div class="job-cloud" aria-hidden="true">
      <span>Pay the bills</span><span>Look after a spouse</span><span>Leave something behind</span><span>Handle the later years</span><span>Stay within reach</span><span>Grow for later</span>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="story">
      <h2 class="story-head">Six jobs your money has in retirement</h2>
      <div class="story-body">
        <p class="lede">Naming the jobs is the first step, and it usually takes one conversation. <mark>Only then does it make sense to ask which tool suits each one.</mark></p>
      </div>
    </div>
    <div class="sheet">
    %%JOBS%%
    </div>
  </div>
</section>

<section class="band" id="insurance">
  <div class="wrap">
    <div class="story">
      <h2 class="story-head">Annuities have a terrible reputation. Most of it is deserved.</h2>
      <div class="story-body">
        <p class="lede">Some are worth it. Most aren't. <mark>Sometimes the right amount of insurance is none.</mark></p>
        <p>If Social Security and a pension already cover your essentials, I'll tell you that and we can both get on with our day.</p>
      </div>
    </div>
    <div class="duo">
      <div class="swap">
        <h3 class="gold">It can fit when</h3>
        <ul class="marks">
          <li>Your essential bills are bigger than Social Security and any pension will cover.</li>
          <li>You want part of your income defined by a contract.</li>
          <li>You can leave that money alone for years, and you've read the fees and surrender charges.</li>
        </ul>
      </div>
      <div class="sheet">
        <h3>It usually doesn't when</h3>
        <ul class="marks">
          <li>You may need the money soon. Most annuities charge for early withdrawals.</li>
          <li>It would take most of your savings.</li>
          <li>Nobody can explain what it does in two sentences.</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="band navy">
  <div class="wrap split">
    <div>
      <h2 class="head">Taxes come up every time.</h2>
      <div class="leaf-stage" aria-hidden="true"><div class="leaf"><span class="leaf-top">April</span><span class="leaf-day">15</span><span class="leaf-note">Already on the calendar.</span></div></div>
    </div>
    <div class="prose">
      <ul class="marks large">
        <li>Required withdrawals from retirement accounts.</li>
        <li>Medicare premiums.</li>
        <li>How much of your Social Security is taxed.</li>
      </ul>
      <p>Income decisions change each of these. As a Tax Planning Certified Professional (TPCP®), I work out what a recommendation is likely to do to your taxes before you decide, and I write down the questions worth taking to your CPA.</p>
      <p class="fine">This is education, not tax advice. Review any estimate with your CPA.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="story">
      <h2 class="story-head">Four conversations to decide. One a year after that.</h2>
      <div class="story-body">
        <p class="lede">About a month, at your pace.</p>
        <ol class="steps">
          <li><div><h3>Discovery</h3><p>I ask about your household, your income sources, what your essentials cost and what worries you. Rough numbers are fine. No statements needed.</p></div></li>
          <li><div><h3>My recommendation</h3><p>I show you what I'd do and why, in writing: what it costs, how I'm paid, what it does to your taxes and what the contract says.</p></div></li>
          <li><div><h3>Your questions</h3><p>You take it home, read it and poke holes in it. Bring your spouse, your CPA or your most skeptical friend.</p></div></li>
          <li><div><h3>Your decision</h3><p>Yes, no or not now. If it's yes, I handle the paperwork and stay in touch while everything is set up.</p></div></li>
        </ol>
        <div class="callout after">
          <h3>After that, I'm still your agent.</h3>
          <ul class="marks">
            <li>Once a year we go through your contract statement, your beneficiaries and whether your essentials have changed.</li>
            <li>Need a form, a withdrawal or an address change? Call me first.</li>
            <li>When your situation changes, we look again at whether what you own still fits.</li>
          </ul>
        </div>
      </div>
    </div>
  </div>
</section>

%%CTA%%"""

SPINE = {
    "annuity-in-two-sentences": "Annuities, in two sentences",
    "seven-questions": "Seven questions",
    "social-security": "Social Security",
    "pension-or-lump-sum": "Pension or lump sum",
    "rmds": "Required distributions",
    "medicare-surcharge": "The Medicare surcharge",
}

TONES = ["navy", "gold", "cream"]

LIBRARY = """<section class="navy page-hero">
  <div class="wrap hero-top">
    <div>
      <h1>The Boring Library</h1>
      <p class="lede">Short explanations of the decisions that come with retiring. Free to read, no email required and no quiz at the end.</p>
    </div>
    <nav class="spines" aria-label="Library pieces">""" + "".join(
    f'<a class="spine-{TONES[n % 3]}" href="#{i}">{SPINE[i]}</a>' for n, (i, *_) in enumerate(LIBRARY_ITEMS)
) + """</nav>
  </div>
</section>

<section class="band shelf-band">
  <div class="wrap">
    <div class="story">
      <h2 class="story-head">On the shelves</h2>
      <div class="story-body">
        <p class="lede">Six pieces so far. Each one takes a few minutes and ends without a sales pitch.</p>
      </div>
    </div>
    %%SHELF_ALL%%
  </div>
</section>

""" + "".join(
    f"""<section class="tome tome-{TONES[n % 3]}" id="{i}">
  <div class="wrap">
    <article class="article">
      <div class="article-head">
        <h2>{t}</h2>
        <p class="meta">{SHELF_NOTE.get(s, s)}, {m.replace(' min', '-minute read')}</p>
      </div>
      <div class="prose">
        {ARTICLES[i]}
      </div>
    </article>
  </div>
</section>
""" for n, (i, t, s, m) in enumerate(LIBRARY_ITEMS)
) + """
<section class="band library-note">
  <div class="wrap">
    <div class="callout">
      <p>Everything here is general education. It is not a recommendation to buy, sell or replace anything. Take tax questions to your CPA.</p>
      <p>If you'd like a topic covered, write to <a href="mailto:%%EMAIL%%">%%EMAIL%%</a>.</p>
    </div>
  </div>
</section>

%%CTA%%"""

_form_start = CONTACT.index('<form class="form"')
_form_end = CONTACT.index("</form>") + len("</form>")
_FORM = CONTACT[_form_start:_form_end]

CONTACT = """<section class="navy page-hero">
  <div class="wrap">
    <h1>Have the least exciting conversation of your year.</h1>
    <p class="lede">Tell me a little about your situation and I'll reply within one business day. No pitch.</p>
  </div>
</section>

<section class="band">
  <div class="wrap contact-grid">
    <div class="sheet">
      <p class="soft lead-in">We talk by phone or video, wherever you are.</p>
      """ + _FORM + """
    </div>
    <aside class="swap">
      <p class="who"><img src="assets/img/james-caufield-casual.jpg" alt="James Caufield" width="480" height="480"><span><strong>James Caufield</strong>Your message comes straight to me.</span></p>
      <h2>What happens next</h2>
      <ol class="next">
        <li>I reply within one business day.</li>
        <li>We talk by phone or video. Rough numbers are fine.</li>
        <li>You decide what happens next, on your own schedule.</li>
      </ol>
      <p class="fine">Prefer email? Write to <a href="mailto:%%EMAIL%%">%%EMAIL%%</a>. Please don't send account statements or account numbers.</p>
    </aside>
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
    <div class="sheet legal">
      <div class="prose">
        %%PRIVACY_TEXT%%
      </div>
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
    <div class="sheet legal">
      <div class="prose">
        %%DISCLOSURES_TEXT%%
      </div>
    </div>
  </div>
</section>"""
