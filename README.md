<p align="center">
  <picture>
    <img src="./assets/hanan-shafay.svg" width="100%" alt="Hanan Shafay">
  </picture>
</p>

<p align="center">
  <strong>Full-stack development with Python, Flask, React, and MySQL</strong><br>
  Desktop development with C++ / Qt and Java / JavaFX
</p>

<p align="center">
  <a href="#languages-and-tools">Languages and tools</a> ·
  <a href="#projects">Projects</a> ·
  <a href="https://github.com/hananshafay72442?tab=repositories">Repositories</a>
</p>

## Languages and tools

<p align="center">
  <a href="https://www.python.org/" title="Python"><img src="./assets/stack/python.svg" alt="Python" width="38" height="38"></a>
  <a href="https://developer.mozilla.org/en-US/docs/Web/JavaScript" title="JavaScript"><img src="./assets/stack/javascript.svg" alt="JavaScript" width="38" height="38"></a>
  <a href="https://isocpp.org/" title="C++"><img src="./assets/stack/cpp.svg" alt="C++" width="38" height="38"></a>
  <a href="https://dev.java/" title="Java"><img src="./assets/stack/java.svg" alt="Java" width="38" height="38"></a>
  <a href="https://flask.palletsprojects.com/" title="Flask"><img src="./assets/stack/flask.svg" alt="Flask" width="38" height="38"></a>
  <a href="https://react.dev/" title="React"><img src="./assets/stack/react.svg" alt="React" width="38" height="38"></a>
  <a href="https://vite.dev/" title="Vite"><img src="./assets/stack/vite.svg" alt="Vite" width="38" height="38"></a>
  <a href="https://www.sqlalchemy.org/" title="SQLAlchemy"><img src="./assets/stack/sqlalchemy.svg" alt="SQLAlchemy" width="38" height="38"></a>
  <a href="https://www.mysql.com/" title="MySQL"><img src="./assets/stack/mysql.svg" alt="MySQL" width="38" height="38"></a>
  <a href="https://www.pingcap.com/tidb/" title="TiDB"><img src="./assets/stack/tidb.svg" alt="TiDB" width="38" height="38"></a>
  <a href="https://www.qt.io/" title="Qt"><img src="./assets/stack/qt.svg" alt="Qt" width="38" height="38"></a>
</p>

**Languages** &nbsp; `Python` `JavaScript` `SQL` `C++` `Java`

**Web** &nbsp; Flask, React, Vite, SQLAlchemy, MySQL and TiDB

**Desktop** &nbsp; Qt Quick and QML for C++, JavaFX for Java

**Coursework** &nbsp; C++ Advanced, Cisco Networking Academy

## Projects

### Compose

<picture><img align="right" src="./assets/projects/compose.png" width="120" height="86" alt=""></picture> A shared workspace for student teams. Members can write together, sketch on a whiteboard, share files, track deadlines and join a call without leaving their project room.

`Python` `Flask` `SQLAlchemy` `React` `Vite` `TiDB`

[Live app](https://createcompose.com) · [Source code](https://github.com/hananshafay72442/Compose) · [Architecture](https://github.com/hananshafay72442/Compose/blob/main/docs/architecture.md)

<details>
<summary>How live collaboration works and who built it</summary>

- **Shared documents.** Yjs merges edits when two people type at once. A separate Hocuspocus service keeps their editors in sync, while Flask checks who can open the document.
- **Meetings.** Socket.IO coordinates who joins a call. WebRTC carries audio, video and screen sharing.
- **Reopening a chat.** The browser [keeps up to 150 messages per chat](https://github.com/hananshafay72442/Compose/blob/main/frontend/src/features/messaging/chatCache.js) across 20 recent conversations. Reopen one within five minutes and you can read the cached history while the app checks for updates.
- **Contributors.** [Hanan Shafay](https://github.com/hananshafay72442) worked on chat, file caching and mobile PDF viewing. [Mohid Ahmed](https://github.com/MohidAhmed6115) worked on meetings, the Visual Board and the Video Workbench.

</details>

### Vector

<picture><img align="right" src="./assets/projects/vector.png" width="120" height="86" alt=""></picture> A desktop satellite simulator. Schedule launches, follow a countdown, look up satellites by catalog ID and review telemetry alerts.

`C++20` `Qt 6` `Qt Quick` `QML` `CMake`

[Source code](https://github.com/hananshafay72442/Vector) · [Data structures](https://github.com/hananshafay72442/Vector/tree/main/src/core/data_structures)

<details>
<summary>How Vector finds satellites and schedules launches</summary>

- **Catalog.** C++ view models connect the QML screens to the catalog. A separate storage class reads and writes satellite records as JSON.
- **Search.** On startup, the [catalog](https://github.com/hananshafay72442/Vector/blob/main/src/features/satellites/application/SatelliteCatalog.cpp) builds a balanced binary search tree from sorted IDs. Exact lookups take `O(log n)` time while the tree stays balanced. Adding many IDs in order can slow them down.
- **Launches.** Three queues hold pending launches by priority. Within each queue, the oldest request goes first. A stack puts the latest result at the top of the launch history.

</details>

### School Management System

<picture><img align="right" src="./assets/projects/school-management.png" width="120" height="86" alt=""></picture> A desktop app for school administration, fees and library loans. Teachers record attendance and grades, while students can check results, download fee challans and borrow books.

`Java` `JavaFX` `FXML` `Maven` `Apache PDFBox`

[Source code](https://github.com/MohidAhmed6115/School-Management-System) · [Project structure](https://github.com/MohidAhmed6115/School-Management-System#project-structure)

<details>
<summary>How the three modules work together and who built them</summary>

- **Shared records.** The school, fee and library modules have separate JavaFX controllers. The fee module syncs with the student roster, so staff only enter each student once.
- **Semester lookups.** At startup, [SchoolDataStore](https://github.com/MohidAhmed6115/School-Management-System/blob/main/src/main/java/com/util/SchoolDataStore.java) loads attendance and results from local files into memory. A lookup searches just the selected semester’s records without rereading the files.
- **Contributors.** [Hanan Shafay](https://github.com/hananshafay72442) built the school module. [Mohid Ahmed](https://github.com/MohidAhmed6115) built the library and worked with [Umair Hassan](https://github.com/umairhassan1509) on fees.

</details>

### Roshan Rozgar

<picture><img align="right" src="./assets/projects/roshan-rozgar.png" width="120" height="86" alt=""></picture> A hackathon project that connects customers with tradespeople in Islamabad and Rawalpindi. Workers can introduce themselves by voice in Urdu, Roman Urdu or English and review their profile before submitting it.

`Python` `Flask` `SQLAlchemy` `MySQL` `React` `Vite` `GSAP` `Google Gemini` `Groq`

[Source code](https://github.com/hananshafay72442/roshan-rozgar) · [Local setup](https://github.com/hananshafay72442/roshan-rozgar#run-locally)

<details>
<summary>How voice profiles, search and bookings work</summary>

- **Voice profiles.** The [voice API](https://github.com/hananshafay72442/roshan-rozgar/blob/main/backend/app/main/voice.py) uses Groq or Gemini to draft a profile. Flask checks the trade and neighbourhood against known options and leaves unrecognised fields blank for the worker to fill in.
- **Nearby search.** Customers can filter by trade and see available workers in their city ordered by distance. One [grouped query](https://github.com/hananshafay72442/roshan-rozgar/blob/main/backend/app/services/marketplace.py) calculates ratings for all workers, saving a separate query for each profile.
- **Booking.** When either side accepts a price, [one MySQL transaction](https://github.com/hananshafay72442/roshan-rozgar/blob/main/backend/app/main/jobs.py) checks the price, confirms the job and reserves the worker. If another customer has already booked them, the transaction rolls back.

</details>
