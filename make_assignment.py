"""Generates content/assignment.html from the list of evaluations below.
Run:  python make_assignment.py  (then python build.py)
"""
from pathlib import Path

EVALS = [
    ("1", "Feedback form", "eval1/index.html",
     "<p>A login page followed by an event feedback form, written in plain HTML, CSS and JavaScript.</p>",
     ["The username must contain letters only (checked with a regular expression), and the password must be 5 to 10 characters long.",
      "After a successful login the login form is hidden and the home page with the event list is shown, without reloading the page.",
      "The feedback form rates Food and Internet; both must be answered before the thank-you summary is shown."],
     ["Messages appear under the form instead of <code>alert()</code> boxes, which are often blocked inside Google Sites.",
      "<code>summary()</code> now checks that an option is actually selected in both groups.",
      "The layout is centred in a card, with a cleaner style for the inputs, radio groups and buttons."],
     [("index.html", "eval1/index.html"), ("sihFeedback.js", "eval1/sihFeedback.js"), ("sihFeedback.css", "eval1/sihFeedback.css")]),
    ("2", "Car rental management", "eval2/index.html",
     "<p>A car rental system with an Express server and a MySQL database of staff and vehicles. Admins add staff and cars, change prices and delete cars; the display page lists every car with the staff member responsible for it.</p>",
     ["Two tables, <code>staff</code> and <code>vehicle</code>, linked by a foreign key.",
      "<code>POST /addCar</code> first checks that the staff member exists, then inserts the car.",
      "<code>/addStaff</code>, <code>/deleteVehicle</code>, <code>/updatePrice</code> and <code>/getCars</code> (a JOIN of both tables) complete the CRUD operations."],
     ["GitHub Pages cannot run Node.js or MySQL, so when you press Run the same routes are answered inside the browser (<code>browser-server.js</code>), with the tables kept in memory. The server console at the bottom of the app shows each request and reply.",
      "Delete and update now report when no vehicle has that ID.",
      "The three pages (home, admin, display) are one app with a menu, a card for each admin form and a table for the fleet."],
     [("schema.sql", "eval2/schema.sql"), ("server.js", "eval2/server.js"), ("index.html", "eval2/index.html"),
      ("app.js", "eval2/app.js"), ("browser-server.js", "eval2/browser-server.js")]),
    ("3", "Event registration system", "eval3/app/index.html",
     "<p>A React app where a user logs in, browses upcoming events and registers for one. It uses components, props, state with <code>useState</code> and routing with React Router.</p>",
     ["<code>App</code> holds the login and registration state and passes it down as props.",
      "Routes: <code>/events</code> shows the event list and the registration form; <code>/registration</code> shows the submitted details and redirects back if nothing was submitted.",
      "<code>EventPage</code> uses <code>useNavigate</code> to move to the details page after a successful registration."],
     ["Added the <code>EventPage</code> and <code>RegistrationPage</code> components that <code>App</code> imports.",
      "<code>HashRouter</code> instead of <code>BrowserRouter</code>, and <code>createRoot</code> instead of the old <code>ReactDOM.render</code>, so it runs on GitHub Pages with React 18.",
      "Login errors are shown on the page, the email is prefilled after login, and there is a log out button."],
     [("App.jsx", "eval3/src/App.jsx"), ("main.jsx", "eval3/src/main.jsx"),
      ("LoginForm.jsx", "eval3/src/components/LoginForm.jsx"), ("EventList.jsx", "eval3/src/components/EventList.jsx"),
      ("RegistrationForm.jsx", "eval3/src/components/RegistrationForm.jsx"),
      ("RegistrationDetails.jsx", "eval3/src/components/RegistrationDetails.jsx"),
      ("EventPage.jsx", "eval3/src/pages/EventPage.jsx"), ("RegistrationPage.jsx", "eval3/src/pages/RegistrationPage.jsx"),
      ("styles.css", "eval3/src/styles/styles.css")]),
    ("4", "Railway management system", "eval4/index.html",
     "<p>A railway portal with two roles. Staff update the status of trains; passengers view trains, book tickets and see their bookings. The Express server creates the MySQL database, its three tables and sample data on start-up.</p>",
     ["Tables <code>users</code>, <code>trains</code> and <code>tickets</code>, with foreign keys from tickets to users and trains, and ENUM columns for roles and statuses.",
      "<code>/register</code> and <code>/login</code> for both roles; <code>/updateTrainStatus</code> for staff.",
      "<code>/viewTrains</code>, <code>/bookTicket</code> and <code>/viewBookedTickets</code> (a JOIN filtered by user) for passengers."],
     ["Fixed the last <code>console.log</code>, which was missing the backticks around its template string.",
      "Added a frontend (<code>index.html</code>, <code>app.js</code>) with a screen for each role. As in Evaluation 2, the routes run inside the browser when you press Run, and the server console shows every request.",
      "Cancelled trains cannot be booked, and the ticket list shows each ticket's status."],
     [("server.js", "eval4/server.js"), ("index.html", "eval4/index.html"), ("app.js", "eval4/app.js"),
      ("browser-server.js", "eval4/browser-server.js")]),
]


def li(items):
    return "".join(f"      <li>{s}</li>\n" for s in items)


toc = "\n".join(f'        <li><a href="#e{n}"><b>{n}.0</b>{t}</a></li>' for n, t, *_ in EVALS)
out = f'''<section class="banner">
  <div class="wrap banner-in">
    <div>
      <h1>Assignment</h1>
      <p class="tagline">Lab evaluations: the code, and the page it produces</p>
      <p>These are my four Web Technologies lab evaluations, in order. Each one shows its source code file by file. Press <b>Run</b> under the code to start the program and use it right here on the page.</p>
      <p>They move up the stack one step at a time: a plain HTML, CSS and JavaScript form, an Express and MySQL back end, a React front end, and finally a full system with user roles.</p>
    </div>
    <nav class="toc" aria-label="On this page">
      <h2>On this page</h2>
      <ol>
{toc}
      </ol>
    </nav>
  </div>
</section>

<main class="wrap">
'''
for n, title, run, intro, shows, changes, files in EVALS:
    tabs = []
    for i, (name, path) in enumerate(files):
        sel = "true" if i == 0 else "false"
        tabs.append(f'        <button type="button" role="tab" aria-selected="{sel}" data-src="assignment/{path}">{name}</button>')
    tabs = "\n".join(tabs)
    out += f'''  <section class="sec" id="e{n}">
    <h2><span class="n">{n}.0</span>Evaluation {n}: {title}</h2>
    {intro}
    <h3>What it does</h3>
    <ul>
{li(shows)}    </ul>
    <h3>Changes I made</h3>
    <ul>
{li(changes)}    </ul>
    <h3>Code</h3>
    <div class="code-viewer">
      <div class="code-tabs" role="tablist" aria-label="Files of evaluation {n}">
{tabs}
      </div>
      <pre><code>Loading...</code></pre>
    </div>
    <div class="btn-row">
      <button type="button" class="btn run" data-run="assignment/{run}">Run</button>
      <a class="btn ghost" href="assignment/{run}" target="_blank" rel="noopener">Open in new tab</a>
    </div>
    <div class="app-frame run-out" hidden>
      <div class="run-label">Output</div>
      <iframe title="Evaluation {n} output"></iframe>
    </div>
  </section>

'''
out += "</main>\n"

root = Path(__file__).parent
missing = [p for *_, files in EVALS for _, p in files if not (root / "assignment" / p).exists()]
missing += [run for _, _, run, *_ in EVALS if not (root / "assignment" / run).exists()]
assert not missing, f"missing files: {missing}"
(root / "content" / "assignment.html").write_text(out, encoding="utf-8")
print("wrote content/assignment.html")
