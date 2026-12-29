"""The written notes. Kept apart from gen_site.py so prose can be edited
without touching the layout code."""

KICKER = "Note 01 · Factooooo · 7 min"

TITLE = "One .exe, one file, no server"

LEDE = (
    "Factooooo is maintenance management for a small factory, and it is deliberately the least "
    "impressive architecture I could defend: a single Windows program, one SQLite file, no network. "
    "Here is why that was the hard choice rather than the lazy one, and what it cost."
)

SECTIONS = [
    ("The setting decides the architecture", """
<p>A maintenance PC on a shop floor is usually not a nice place for software. It sits under a desk next
to a machine, it is often offline, it is behind whatever the company's network does to unknown things,
and the person using it has a shift to finish. Anything that needs a server, an account or a connection
is a support ticket waiting to happen — and the support ticket is me, at 9pm, on the phone.</p>
<p>So the constraint came first: <strong>it has to work with the network cable pulled out</strong>, on a
machine that has nothing installed, and it has to survive being copied onto a USB stick. Every decision
below follows from that one sentence.</p>
"""),

    ("A file you can copy beats a service you have to reach", """
<p>All data lives in <code>factooooo.db</code> next to the application. A backup is a file copy. Restoring
is putting the file back. If the customer changes IT suppliers, sells the machine, or opens the database
in any SQLite browser five years from now, the records are still there and still readable.</p>
<p>That also makes the demo honest. A new install contains a sample plant — six machines, twenty-four work
orders — and every row carries a <code>source</code> column that says where it came from. Simulated,
imported and typed data can coexist in one file without anybody mistaking the demonstration for a real
history, which is the failure mode of every "demo mode" I have seen shipped.</p>
"""),

    ("Three decisions I would defend in a review", """
<h3>1. <code>node:sqlite</code> instead of a native module</h3>
<p>The obvious choice is <code>better-sqlite3</code>. It is faster and it is everywhere. It is also a
native module: without a matching prebuilt binary it wants Python and MSVC Build Tools, about four
gigabytes of toolchain, and a rebuild whenever the Electron ABI moves. <code>node:sqlite</code> ships
inside Electron's own Node, so the build stays deterministic on a machine that has neither. I lose some
speed on queries that take two milliseconds anyway; I gain a build that cannot fail because of a
compiler I do not control.</p>

<h3>2. Overdue is derived, never stored</h3>
<p>A job is late when its planned finish has passed and it is not completed. That is a calculation, so it
is a calculation: computed from the same rows the rest of the app reads. There is no <code>is_late</code>
column to forget to update, and the dashboard and the task list cannot disagree about whether a job is
late — because they are not two pieces of state, they are one.</p>

<h3>3. Master data refuses to disappear</h3>
<p>Deleting a machine that has work orders, or a technician who has a history, is refused rather than
cascaded. The database has a dependency and the interface says so instead of silently taking the history
with it. Dusty data is recoverable; deleted history is not.</p>
"""),

    ('What "finished" means in this repository', """
<p>A release is not a build that compiled. <code>npm run verify</code> runs the typecheck, the unit tests,
the production build, and then launches the real application with <code>--selftest</code> against a
throwaway database — so the thing that is checked is the thing that ships, on a database that cannot
touch a customer's records.</p>
<p>Publishing is also verified, and that lesson was learned the hard way. Two releases in a row lost their
second upload to a DNS blip and left a draft that looked fine at a glance. The script that publishes now
retries, publishes the draft, and then compares the size of every uploaded asset against the file on
disk. A release is not published until those numbers match.</p>
"""),

    ("The limits, stated plainly", """
<p>The application is not code-signed, so Windows shows "unknown publisher" on first run and the install
guide tells people to click <em>More info → Run anyway</em>. The interface is English only, although six
more languages are written and tested and simply not connected to the screens yet. Roles are a
convenience rather than a security boundary — anybody at that computer can switch back to supervisor,
and the app says so instead of hinting otherwise. Nothing is connected to machinery: the data is what
people type in.</p>
<p>Those are not marketing caveats. They are the four things a customer discovers in the first week, and
it is better that they read them here than find them while a machine is down.</p>
"""),

    ("What I would do next", """
<p>Code signing first, because it is the only limit that costs a non-technical person real fear. Then the
language files, which are written and waiting. Then a CSV import for machines and part numbers, so
setting up a plant is a spreadsheet rather than an evening of typing.</p>
<p>The architecture would not change for any of them, which is the sign that the local-first decision was
the right one.</p>
"""),
]
