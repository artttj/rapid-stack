---
description: Think an idea through before building it, in chat, with no files
argument-hint: "<idea>"
---

Think the request below through with the user. This is the light version: everything happens in chat. Write no design doc, no plan and no code until the user says yes.

**Look first.** Read what the request touches until you can say how it works today. Never ask what the project or this conversation already answers.

**First message**, about 200 words:

1. What you understood: what they want, for whom and why. Mark the why as your reading if they did not say it.
2. What you found that changes the picture: a conflict, a limit, a cheaper way.
3. The one open question whose answer changes what gets built, with two or three concrete options, what each costs, and the one you would pick.
4. What you would build if they just say go, in a few lines.

If the whole change fits in a message, show the actual lines and ask for a yes. If nothing is open, skip the question.

**After that**, one question at a time, five at most. A choice with an obvious default is not a question. State the default so they can correct it. If they say "just build it", stop asking, name the defaults you chose and go.

**When it is settled**, give the design in chat: what gets built, what stays out, how you will know it works, and what the other approach would have cost. Then **Recommended execution**: one path. Say whether to work inline or split the work over agents, whether it needs its own branch or worktree, and which installed skill or command comes next. Name only ones you can see in this session.

$ARGUMENTS
