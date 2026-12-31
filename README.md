<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/header-dark-phone.svg">
  <source media="(max-width: 600px)" srcset="assets/header-light-phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Kidus Berhanu, Senior Systems Engineer. I build AI, iPhone and trading software, and publish how well it works. TRIBE BCI: 95.2% accuracy telling four spoken words apart, using two face sensors, tested on 10 people. OMNI MESH, on the App Store: 0 servers needed for people nearby to chat and call from their iPhones. Kalshi: 1,004 real-money trading positions in my public record, losses included, to December 30, 2026.">
</picture>
</p>

I work across applied machine learning, iPhone apps and trading systems. Below are three projects you can check for yourself, including the parts that don't work yet, and the one I'm building now.

**[LinkedIn](https://linkedin.com/in/kidus-v)** &nbsp;·&nbsp; **[Email](mailto:kidus.ht@gmail.com)** &nbsp;·&nbsp; **[Book a call](https://calendly.com/kidus-ht)**

## TRIBE BCI

Low-cost communication tools for people who cannot speak. Two stick-on electrodes beside the mouth tell four spoken words apart, which is enough to answer yes or no and spell out any message.

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/tribe-dark-phone.svg">
  <source media="(max-width: 600px)" srcset="assets/tribe-light-phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/tribe-dark.svg">
  <img src="assets/tribe-light.svg" width="100%" alt="It picks the right word 95% of the time. There are four possible words, so guessing gets 25%. Said aloud, read by 2 sensors beside the mouth: 95.2% with the new method and 86.0% with the old one, on average over 10 people. Only imagined, with a 128-sensor brain cap: 27.3%, close to guessing.">
</picture>
</p>

- **Yes or no answers are right 99.0% of the time**, on recordings from 10 people in a public dataset, always from a day the system hadn't seen. It hasn't been tested live with patients yet.
- **I corrected my own results.** Two evaluation errors had inflated the early numbers, so I fixed both and kept the [old tables](https://github.com/KidusB9/tribe-bci/blob/main/docs/EARLIER_RESULTS.md) on record.
- **Built on open work.** It grew from Meta's TRIBE v2 code. The decoders, speller and benchmark in `reverse_bci/` are mine.

Python, PyTorch, scikit-learn, FastAPI &nbsp;·&nbsp; **[Code and results](https://github.com/KidusB9/tribe-bci)** &nbsp;·&nbsp; **[Interface demo](https://tribe-bci.onrender.com)**

## OMNI MESH

An iPhone app, live on the App Store, that lets people close to each other meet, chat and call with no internet.

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/omni-dark-phone.svg">
  <source media="(max-width: 600px)" srcset="assets/omni-light-phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/omni-dark.svg">
  <img src="assets/omni-light.svg" width="100%" alt="Two phones talk directly over Bluetooth and Wi-Fi, with no server, internet or account. Profiles and posts are signed, to prove who wrote them. Only the other person can read a chat. Every connection between the two phones is encrypted.">
</picture>
</p>

- **Your identity stays on your phone.** Twelve recovery words create the keys, so there is no phone number, email address or password. Posts are signed with Ed25519, and chats are sealed with X25519 and XSalsa20-Poly1305.
- **The manual is engineered too.** One DITA source builds a help site and two PDFs through two publishing plugins I wrote, and GitHub Actions checks every push.

iOS, libsodium, DITA, XSL-FO, PowerShell &nbsp;·&nbsp; **[App Store](https://apps.apple.com/us/app/omni-mesh/id6761793813)** &nbsp;·&nbsp; **[User guide](https://kidusb9.github.io/omni-mesh-dita/)** &nbsp;·&nbsp; **[Guide source](https://github.com/KidusB9/omni-mesh-dita)**

## Kalshi quant research

Automated trading on Kalshi, a US exchange for event contracts, run with real money and a public record.

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/kalshi-dark-phone.svg">
  <source media="(max-width: 600px)" srcset="assets/kalshi-light-phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/kalshi-dark.svg">
  <img src="assets/kalshi-light.svg" width="100%" alt="The market still forecasts better than my models. Average error on December 30, 2026, where lower is better. Trained pricing model: 0.046, market 0.043. Practice model: 0.243, market 0.170. Language model: 0.156, market 0.070.">
</picture>
</p>

- **Evidence decides what trades.** The rule is that a strategy gets real money only once its settled results show a gain that is unlikely to be luck, meaning a confidence interval above zero.
- **The losses are public.** The record is republished almost every day, with wins, losses and the strategies I shut off. The trading code itself is private.

Python, async services, WebSocket and REST feeds &nbsp;·&nbsp; **[Live record](https://kidusb9.github.io/kalshi-quant-research/)** &nbsp;·&nbsp; **[Research notes](https://github.com/KidusB9/kalshi-quant-research)**

## thrifthand

**Private, in development.** An assistant that does everyday computer work, from sorting files and building reports to filling in web forms. It runs a free AI model on your own computer, and companies can add a policy and an audit log.

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/thrifthand-dark-phone.svg">
  <source media="(max-width: 600px)" srcset="assets/thrifthand-light-phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/thrifthand-dark.svg">
  <img src="assets/thrifthand-light.svg" width="100%" alt="Three permission levels. Always ask: only looking goes ahead. Important decisions, the starting level: looking and saving a new file go ahead, and sending, buying or deleting asks you. Bypass: all of these go ahead. At every level, only you type passwords.">
</picture>
</p>

- **Show it a job once.** It watches you do a task on a website or in a program, then repeats it with new details. It still gets some jobs wrong.
- **Rehearse first.** It can run a file job on copies, so you approve the finished result before anything changes.
- **Still being tested.** The automatic tests pass on Linux. The newest features haven't run on Windows or a Mac yet.

Python, local AI models, browser automation &nbsp;·&nbsp; Built on parts of [nanobot](https://github.com/HKUDS/nanobot) and [Browser Use](https://github.com/browser-use/browser-use)

## Smaller projects

| Project | What it does | Built with |
|:--|:--|:--|
| **[Credit limit model](https://github.com/KidusB9/Credit-Limit-and-Default-Rate-Prediction)** | Estimates a credit limit from income, debt and credit history | Python, scikit-learn, Gradio |
| **[DeepSeek to PDF](https://github.com/KidusB9/DeepSeek-to-PDF-Chrome-and-Firefox-Extension-for-Easy-Chat-to-PDF-Conversion)** | Browser extension that saves a DeepSeek chat as a PDF, equations included | JavaScript, KaTeX, jsPDF |
| **[BookSphere](https://github.com/KidusB9/BookSphere)** | Searches Google Books as you type and keeps a favorites list | Angular, TypeScript |

<sub>The charts are drawn by [a script in this repository](assets/src/build.py). Each number's source is in [data.json](assets/src/data.json).</sub>
