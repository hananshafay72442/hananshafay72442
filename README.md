<img src="https://raw.githubusercontent.com/hananshafay72442/hananshafay72442/main/assets/margalla.svg" alt="Hanan Shafay · Web applications and desktop software. Faisal Mosque against the Margalla Hills at dusk." width="100%">

[Compose](#compose)　·　[Roshan Rozgar](#roshan-rozgar)　·　[Toolkit](#toolkit)　·　[Public repositories](https://github.com/hananshafay72442?tab=repositories)

I’m Hanan Shafay, a student developer in Pakistan. I build web apps with React and Flask and desktop software with Qt and JavaFX. I’m currently working on Compose, a shared workspace for student teams.

## Selected work

### Compose

Compose gives student groups a room for the whole project. Teammates can chat, edit documents together, pin references to a visual board, and track deadlines. On mobile, conversations are grouped by room so teammates can pick up where they left off.

[Try Compose ↗](https://createcompose.com)　·　[Browse the code ↗](https://github.com/hananshafay72442/Compose)　·　[Read the architecture ↗](https://github.com/hananshafay72442/Compose/blob/main/docs/architecture.md)

<details>
<summary><strong>How a room stays in sync</strong></summary>

Yjs and Hocuspocus handle concurrent document edits. Socket.IO alerts room members when something changes, and the browser fetches the updated data from Flask. Meetings use WebRTC for audio, video, and screen sharing.

[Explore workspaces and tools](https://github.com/hananshafay72442/Compose/blob/main/docs/features/workspaces.md)

</details>

### Roshan Rozgar

Roshan Rozgar (روشن روزگار) is a neighbourhood marketplace for skilled trades in Islamabad and Rawalpindi. A worker can record an introduction in Urdu. A customer finds someone nearby, discusses the job by voice or text, and agrees on a price in rupees.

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
| React · Vite · GSAP | Python · Flask · SQLAlchemy · MySQL · TiDB | C++ · Qt · Java · JavaFX |

**Coursework** · C++ Advanced, Cisco Networking Academy · STL containers, algorithms, and templates
