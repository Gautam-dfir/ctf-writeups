# SuperSync (Web, 269 solves)  —  TUCTF{D0yousupp0rtr0b0t$}

Target: https://supersync.tuctf.com

1. /news/october-update article mentions an internal "request replay console"
   at /support/replay.
2. /support/replay lists support tickets with captured HTTP request sequences.
3. Ticket #4418 ("Conference dashboard inaccessible") capture includes
   organizer_jane's live session cookie:  summit_session=CONF-4bd8f7-29f1c8
   and the route /organizer/dashboard.
4. Replay with that cookie:
   curl https://supersync.tuctf.com/organizer/dashboard \
        -H "Cookie: summit_session=CONF-4bd8f7-29f1c8"
   Pinned organizer note -> TUCTF{D0yousupp0rtr0b0t$}

Root cause: support tooling stores/returns real session tokens in request
captures (sensitive data exposure -> session hijack / broken access control).
