# WrapVault — IN PROGRESS (black-box, stuck)
Goal per description: reach the internal flag endpoint (SSRF). "New accounts finish onboarding asynchronously."
Surface found (route scan done): /api/auth/{register,login,logout}, /api/chat, POST /recaps, GET /recaps/:id,
POST /api/v1/recaps/{snapshot,report,export} {recapId} → always 403 "Forbidden." for our accounts.
- register → {"role":null,"onboarding":"pending"}; never changes (old acct from 18:40 still 403).
- Ruled out: mass-assignment (role/onboarding/user.role ignored), email-domain roles, reserved usernames
  (usernames not unique), login race during registration, dashboard-visit race, NoSQL operator injection
  on login (array password only works via string coercion), Host/X-Forwarded-For/internal headers, body shapes.
- Recap markdown sanitizer is strict (drops id/class/style/handlers/forms/inputs/meta/iframe; keeps title, open, <template>).
  Page text: "notes are saved — and exported — exactly as you type them" → export likely renders raw HTML server-side (SSRF).
- Riley (support chat) never replied; KaTeX 0.16.22 preview in closed shadow root reads #math-snippet (ids stripped, so no clobbering).
- Server shows intermittent connection resets under load — keep request rate low.
Open ideas: what grants a role (unknown); recap IDs are global but other users' recaps 404.
