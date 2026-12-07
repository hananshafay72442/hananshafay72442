<img src="https://raw.githubusercontent.com/hananshafay72442/hananshafay72442/main/assets/margalla.svg" alt="Hanan Shafay · Web applications and desktop software. Faisal Mosque against the Margalla Hills at dusk." width="100%">

[Selected work](#selected-work)　·　[Toolkit](#toolkit)　·　[Public repositories](https://github.com/hananshafay72442?tab=repositories)

I’m Hanan. I build web apps with React and Flask, and desktop software with Qt and JavaFX. One project you can explore here is a marketplace where a tradesperson can set up a profile by speaking Urdu.

## Selected work

### [Roshan Rozgar　·　روشن روزگار](https://github.com/hananshafay72442/roshan-rozgar)

A neighbourhood marketplace for skilled trades in Islamabad and Rawalpindi. A worker records an introduction. A customer finds someone nearby, discusses the job by voice or text, and agrees on a price in rupees.

[Browse the code ↗](https://github.com/hananshafay72442/roshan-rozgar)　·　[Run it locally ↗](https://github.com/hananshafay72442/roshan-rozgar#run-locally)　·　[Latest commits ↗](https://github.com/hananshafay72442/roshan-rozgar/commits/main/)

<details>
<summary><strong>Behind the interface</strong> — turning a voice note into a profile</summary>

A worker can describe their trade in Urdu, Roman Urdu or English. The app drafts a profile from the recording. Before publishing, the worker can listen back and correct their name, neighbourhood, trade or experience.

[Explore the frontend](https://github.com/hananshafay72442/roshan-rozgar/tree/main/frontend)

</details>

<details>
<summary><strong>Behind the booking</strong> — keeping two customers from booking the same worker</summary>

Both people can make a counteroffer. When one accepts, the API confirms the booking and marks the worker as booked in the same database transaction. Completing or cancelling the job releases the worker according to their availability setting.

[Explore the backend](https://github.com/hananshafay72442/roshan-rozgar/tree/main/backend)

</details>

## Toolkit

| Interfaces | Services & data | Desktop |
| :--- | :--- | :--- |
| React · Vite · GSAP | Python · Flask · SQLAlchemy · MySQL | C++ · Qt · Java · JavaFX |
