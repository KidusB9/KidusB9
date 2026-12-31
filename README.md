<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/header-dark-phone.svg">
  <source media="(max-width: 600px)" srcset="assets/header-light-phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Kidus Berhanu, Senior Systems Engineer. I build AI, iPhone and trading software, and publish how well it works. TRIBE BCI, tested on 10 people: 95.2% of the time it knows which of four words a person said, from two sensors on the face. Guessing gets 25%. OMNI MESH, on the App Store: no internet needed to text and call people near you, from iPhone to iPhone, even where there is no signal. Kalshi trading, to December 30, 2026: 1,004 trades my software made with real money. I publish the results, losses included.">
</picture>
</p>

I build software and measure whether it really works. The first three projects below are public, so you can check them yourself. The fourth is private and still being built.

**[LinkedIn](https://linkedin.com/in/kidus-v)** &nbsp;·&nbsp; **[Email](mailto:CidusBerhan@outlook.com)** &nbsp;·&nbsp; **[Book a call](https://calendly.com/kidus-ht)**

## TRIBE BCI

**Software that turns signals from two stick-on face sensors into words, made to help people who can't speak.**

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/tribe-dark-phone.svg">
  <source media="(max-width: 600px)" srcset="assets/tribe-light-phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/tribe-dark.svg">
  <img src="assets/tribe-light.svg" width="100%" alt="It picks the right word 95% of the time. There are four words, so guessing gets 25%. Said aloud, read by 2 sensors beside the mouth: 95.2% with the new method and 86.0% with the earlier one, on average over 10 people. Only imagined, read by 128 brain sensors: 27.3%, close to guessing.">
</picture>
</p>

- **Who it's for:** people who have lost their voice, for example after throat surgery, but can still move their mouth.
- **How it works:** the sensors pick up tiny signals from the face muscles, and the software works out which of four words the person said. Those four words are enough to answer yes or no, choose a ready-made phrase or spell a message.
- **Status:** a research project with free, public code. It isn't a medical product, and no patient has tried it yet.
- **Tested:** on published recordings of 10 people speaking aloud. It learned from two days of recordings and was tested on a third. It got 95 of every 100 words right, and 99 of every 100 yes or no answers.
- **Safeguards:** in yes or no mode it stays silent when it isn't sure. I also found two mistakes in my early tests that made the results look too good, fixed them and left the [old results](https://github.com/KidusB9/tribe-bci/blob/main/docs/EARLIER_RESULTS.md) public.
- **What I built:** the part that recognizes the words, the spelling tool and the tests. I started from TRIBE v2, a project that Meta made public.

**[Code and results](https://github.com/KidusB9/tribe-bci)** &nbsp;·&nbsp; **[Try the demo](https://tribe-bci.onrender.com)**

<sub>For engineers: Python, PyTorch, scikit-learn, MiniRocket, FastAPI. Two-electrode EMG, recording days held out. My code is in `reverse_bci/`.</sub>

## OMNI MESH

**An iPhone app that lets you text and call people near you when there is no signal and no internet.**

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/omni-dark-phone.svg">
  <source media="(max-width: 600px)" srcset="assets/omni-light-phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/omni-dark.svg">
  <img src="assets/omni-light.svg" width="100%" alt="Messages go straight from phone to phone over Bluetooth and Wi-Fi, with no internet and no account. Profiles and posts carry proof of who wrote them. Only the other person can read a chat. Every connection is scrambled on the way, which is called encryption.">
</picture>
</p>

- **Who it's for:** adults who want to meet and talk to people around them who share their interests.
- **How it works:** the phones find each other over Bluetooth and Wi-Fi. When two people both say hi, they can chat, call and leave each other notes.
- **Status:** live on the App Store.
- **Limits:** both people need the app open and have to be close together. One phone can connect to 7 others at once.
- **Safeguards:** there is no account, so it never asks for a phone number, email address or password. What you share goes only between phones, and only the person you write to can read your chats.
- **What I built:** the app and its user guide, which is published as a website and two PDFs. Every change to the guide is checked automatically.

**[App Store](https://apps.apple.com/us/app/omni-mesh/id6761793813)** &nbsp;·&nbsp; **[User guide](https://kidusb9.github.io/omni-mesh-dita/)** &nbsp;·&nbsp; **[Guide source](https://github.com/KidusB9/omni-mesh-dita)**

<sub>For engineers: iOS, Multipeer Connectivity, libsodium. Ed25519 signatures, chats sealed with X25519 and XSalsa20-Poly1305. Guide in DITA and XSL-FO, built with PowerShell and GitHub Actions.</sub>

## Kalshi quant research

**Software that trades by itself, with small amounts of real money, on Kalshi: a US exchange where people trade on whether something will happen, such as who wins an election or how hot tomorrow gets.**

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/kalshi-dark-phone.svg">
  <source media="(max-width: 600px)" srcset="assets/kalshi-light-phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/kalshi-dark.svg">
  <img src="assets/kalshi-light.svg" width="100%" alt="Market prices still predict better than my AI models, so the models only practice, and other strategies place the real trades. Average error on December 30, 2026, where lower is better and 0 is perfect. Price model: 0.046, market 0.043. Practice trader: 0.243, market 0.170. Chatbot-style AI: 0.156, market 0.070.">
</picture>
</p>

- **Who it's for:** my own research into whether software can out-predict the market. I publish the answer either way.
- **How it works:** it watches prices, places trades and checks every result. The rule is that a new idea practices without money first, and gets real money only once its results are unlikely to be luck.
- **Status:** running with real money. The AI models in the chart only practice, because the market still beats them.
- **Tested:** 1,004 finished trades from June 20 to December 30, 2026. 795 made money and 209 lost. The losses were bigger than the wins on average, so the total gain after fees is $47.62.
- **Safeguards:** each strategy stops for the day when it loses too much, and an off switch stops them all.
- **What I built:** the trading software, its loss limits, the AI models and the public results page. The trading code itself is private.

**[Live results](https://kidusb9.github.io/kalshi-quant-research/)** &nbsp;·&nbsp; **[Research notes](https://github.com/KidusB9/kalshi-quant-research)**

<sub>For engineers: Python, async services, WebSocket and REST feeds. Forecasts scored by Brier score against the market price. Strategies gated on a bootstrap confidence interval above zero.</sub>

## thrifthand

**An assistant that does everyday computer work for you, such as sorting files, making reports and filling in web forms.**

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/thrifthand-dark-phone.svg">
  <source media="(max-width: 600px)" srcset="assets/thrifthand-light-phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/thrifthand-dark.svg">
  <img src="assets/thrifthand-light.svg" width="100%" alt="You choose when it has to ask you first. There are three settings. Always ask: it only looks on its own. Important decisions, the starting setting: it looks and saves new files on its own, and asks before sending, buying or deleting. Bypass: it does all of these without asking. In every setting, only you type passwords.">
</picture>
</p>

- **Who it's for:** anyone who repeats the same jobs on a computer, at home or at work.
- **How it works:** you type what you want, or show it a job once and it repeats the job with new details. Its AI runs on your own computer and is free to use.
- **Status:** private and still being built, so there is nothing to download yet.
- **Tested:** its automatic tests pass on Linux. On practice websites it still gets many jobs wrong, and the newest features haven't run on Windows or a Mac yet.
- **Safeguards:** it asks before it sends, buys or deletes anything, unless you switch that off. It can try a file job on copies first. A company can set rules for what it may do and keep a record of every step.
- **What I built:** the assistant, using parts of two public projects, [nanobot](https://github.com/HKUDS/nanobot) and [Browser Use](https://github.com/browser-use/browser-use).

<sub>For engineers: Python, local AI models, browser automation, policy file, audit log.</sub>

## Smaller projects

| Project | What it does | Built with |
|:--|:--|:--|
| **[Credit limit model](https://github.com/KidusB9/Credit-Limit-and-Default-Rate-Prediction)** | Estimates how much credit to offer someone, from their income, debts and credit history | Python, scikit-learn, Gradio |
| **[DeepSeek to PDF](https://github.com/KidusB9/DeepSeek-to-PDF-Chrome-and-Firefox-Extension-for-Easy-Chat-to-PDF-Conversion)** | A browser add-on that saves a chat with the DeepSeek AI as a PDF, math included | JavaScript, KaTeX, jsPDF |
| **[BookSphere](https://github.com/KidusB9/BookSphere)** | Finds books as you type and keeps a list of your favorites | Angular, TypeScript |

<sub>The charts are drawn by [a script in this repository](assets/src/build.py). Each number's source is in [data.json](assets/src/data.json).</sub>
