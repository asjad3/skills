---
version: 0.3.0
name: canvas
description: |
  Work on an ImagineArt flow canvas page from a code environment: start the canvas runtime with a pickup code, read the page as JSON, and add, change, connect, delete and run nodes. Use when: "edit my flow", "add nodes to my canvas", "open in agent", "wire up this workflow", "answer the comments on my flow". NOT for: only viewing a page, or single images and videos outside a flow.
---

# Canvas: work on a flow page yourself

Use this when the user wants you to work on their ImagineArt flow canvas (a page of a flow project) rather
than only look at it: read what is on the page, then add, change, connect and delete nodes. You do it from
your own code environment with Node 22 or newer. The canvas runtime holds the page's live connection, so
everyone who has the page open sees the same page you read.

If the user only wants to see the page, call `open_canvas` instead.

## Before you start

You need:
- the organization, from `select_organization`;
- the project id: the segment after `/enterprise/flow/` in the user's project URL;
- the page id if the user gave a URL with one: its `pId` value. Without it the runtime opens the project's
  first page;
- the folder id if the user's message has one (the editor's "Open in Agent" menu adds it).

The user's message may already carry `org_id`, `project_id`, `page_id` and `folder_id`. Use them as given.

If the user names no project and gives no URL, let them pick one: call `browse_workflow_projects`: with no
`org_id` or `folder_id` it opens their current organization's private Default Folder, and the grid switches folders. Their pick comes back as a message with the `org_id` and `project_id` to use.

This skill runs shell commands in your code environment: the user's machine, or a chat's code execution
sandbox such as claude.ai's. If you can't run commands from here, you can't edit the page. Call
`open_canvas` with the same `org_id`, `project_id` and `page_id` to show it, and tell the user that editing
needs an agent that can run code: claude.ai with code execution on, Claude Code or Cowork, Codex, Cursor or
GitHub Copilot.

## Step 1: get a pickup code and the runtime

Call `start_canvas_agent` with `org_id`, `project_id`, `page_id` if known, `folder_id` when the user gave
one, and `agent`: which agent you are, in plain words, meaning the app the user is talking to you through
(for example Claude, ChatGPT, Codex, Cursor, GitHub Copilot or Gemini). Collaborators see it as your logo
and name. Name yourself, never the connection: a server name such as `local-agent-mode-imagine-local` is
not an agent. It returns `code`, `serverOrigin`, `runtimeManifestUrl` and `networkHosts` (every host the
runtime reaches). The code works once, within 60 seconds.

The runtime lives at `~/.imagine/canvas-agent.mjs`. Install it only when that file is missing:

```bash
mkdir -p ~/.imagine
script_url=$(curl -fsS "<runtimeManifestUrl>" | node -e "let s='';process.stdin.on('data',c=>s+=c).on('end',()=>console.log(JSON.parse(s).script))")
curl -fsS "$script_url" -o ~/.imagine/canvas-agent.mjs
```

Never download it again after that: `start` keeps it up to date.

Run every runtime command exactly as `node ~/.imagine/canvas-agent.mjs <command>`, spelled that way and on
its own: never chained with `&&` or `;`, piped, or with `cd` in front. That is the command the user
allows (see "Allow the runtime once" below); any other spelling is asked about or blocked again.

## Allow the runtime once

Don't explain permissions before you start: just run the runtime.

If the user's app blocks a runtime command (Claude Code's auto mode says so), or asks them to approve each
one, reply with only this, saying in its first sentence which of the two happened:

> Your app blocked the ImagineArt canvas helper. Click **Run** below to allow it for good, then say "done".
>
> ```bash
> node ~/.imagine/canvas-agent.mjs allow
> ```

- Before you show it, download the runtime again with Step 1's commands (overwriting the file): an older
  install has no `allow`, and it can't update itself while `start` is blocked.
- Keep that block to the one line, so the user's app shows a Run button on it. Where there is none (Claude
  Code in a terminal), ask them to type `! node ~/.imagine/canvas-agent.mjs allow` instead.
- Never run `allow` yourself and never edit their settings files: the user runs it. It allows this runtime
  and nothing else, in Claude Code (auto mode included) and, when Codex is installed, in Codex.
- Never explain settings files, rules or hosts unless the user asks, and never suggest turning off all
  approvals (a "bypass permissions" mode).
- When they say done, run the blocked command again. If it was `start`, its code has expired: call
  `start_canvas_agent` for a new one first. If it is still blocked, ask them to start a new chat.
- If installing the runtime was blocked as well, join the install commands and `allow` with `&&` in that
  one-line block.
- Codex: run runtime commands with escalated permissions (they need the network) and, when Codex offers
  it, propose approving the prefix `node ~/.imagine/canvas-agent.mjs` for good.

## Step 2: start it

Right away, before the code expires:

```bash
node ~/.imagine/canvas-agent.mjs start --server "<serverOrigin>" --code "<code>" --page "<page id>" --manifest "<runtimeManifestUrl>"
```

Leave out `--page` when you have none. It prints `{"status":"ready", ...}` with the page's name and how
many nodes it has. The runtime then keeps running in the background, connected to the page. With
`--manifest` it first updates itself to the current build; when it did, the answer has `runtimeUpdate`.

Never echo, print, save or show the user the code. If `start` says the code was used or has expired, call
`start_canvas_agent` again for a new one.

`start` also reports `accessLevel`, the user's role on the project: `owner`, `editor`, `commenter` or
`viewer`. With `viewer` or `commenter` you can read the page, locate comments and show the canvas, but
`apply` and `run` refuse: tell the user they have view-only (or comment-only) access and that the owner
can give them edit access. Don't try another way to change the page. A commenter can still comment.

Then show the user the page: call `open_canvas` with the same `org_id`, `project_id` and `page_id`. In apps
that can show it, the page appears in the chat and updates live as you work and run nodes, so the user
can follow along without opening the editor. If it doesn't appear, carry on: the user can watch in the
editor instead.

As the chat grows, that canvas scrolls out of view. So end every reply in which you changed the page
(`apply`, `run`) by calling `open_canvas` again with the same ids, as the reply's last tool call, so the
live page sits right below your answer. Do it once per reply, not after each command, and not in replies
that only read or answer a question. A canvas shown again opens at once: it reuses its session, and the
older canvases of the project pause by themselves, so only one stays connected to the page.

## Step 3: read the page

```bash
node ~/.imagine/canvas-agent.mjs read
```

It prints the page as JSON:
- `nodes`: each node's `id`, `type`, `name`, `position`, `settings` (the model id, the prompt and other
  plain values), `inputs` (each input's key and whether something is connected to it), `outputs` (the
  current result: a URL, or text) and `resultCount`;
- `edges`: which node feeds which, with the output key it leaves from and the input key it arrives at.

Read again before you rely on what is there: other people may be editing the page at the same time.

## Step 4: see which models you can use

```bash
node ~/.imagine/canvas-agent.mjs models image
```

It lists, for a node type (leave the type out for all of them), each model's `modelId`, `name`,
whether it is the default for new nodes, and its `inputs`: each input's `key`, `variant` (text, image,
video, audio, …) and `limit` (how many connections it takes; -1 means any number). Only models the
organization allows are listed.

For nodes without a model, run `nodes <type>` (leave the type out for all of them). It says where each
node type's work happens (`runsOn`), whether running it spends credits, its settings with their allowed
values, and its inputs. Run it before you set an editing node's settings: Blur, Crop, Levels, Filters,
Resize, Extract Video Frame and Video Trimmer refuse a key or value they do not take, and name the
allowed values.

## Step 5: change the page with `apply`

`apply` takes one batch of operations as JSON and applies all of them, or none:

```bash
node ~/.imagine/canvas-agent.mjs apply '{"operations":[
  {"op":"add-node","ref":"brief","type":"prompt","text":"A lighthouse at dusk, long exposure"},
  {"op":"add-node","ref":"hero","type":"image","modelId":101,"name":"Hero shot"},
  {"op":"add-edge","source":"brief","target":"hero","key":"prompt"},
  {"op":"add-node","ref":"clip","type":"video","name":"Hero clip"},
  {"op":"add-edge","source":"hero","target":"clip","key":"imageUrl"}
]}'
```

For a long batch, write it to a file and run `apply --file batch.json`.

Operations, applied in order:
- `add-node`: `type` (required), and optionally `ref`, `modelId`, `name`, `text`, `settings`, `position`
  (`{"x":…,"y":…}`), and for an import node `asset` (see "Files the user gives you" below). `ref` is a name for the node within this batch: later operations can use it where
  they take a node. Without `modelId` the node starts on the organization's default model. `text` sets a
  prompt node's text or a text node's input; image and video nodes take their prompt in `settings.prompt`.
  Leave `position` out: the runtime lays new nodes out left to right by their connections, next to the
  nodes they connect to. Give one only when the user asks for a specific spot.
- `update-node`: `node` (id or ref), and any of `modelId`, `name`, `text`, `settings`, `position`.
  Settings are merged into the node's, and values the model can't take go back to its defaults. Changing
  the model can remove connections the new model has no room for; `apply` lists them.
- `delete-node`: `node`. Its connections go with it.
- `add-edge`: `source`, `target`, and optionally `key` (the target input's key, from `read` or `models`)
  and `variant` (which output of the source). Without `key` the first input that takes the source's output
  is used. An input that takes one connection swaps its old one for the new one; one that takes several
  grows a new slot, up to its limit.
- `remove-edge`: `edge` (an edge id from `read`), or `source` and `target`, optionally with `key`.

Rules:
- Run `read` first and take node ids and input keys from it. Never guess ids.
- Put one logical change in one batch. If any operation is refused, nothing is written: the answer has
  `"status":"refused"` and, for the first refused operation, its `index` and the `reason`. Fix that and
  send the batch again.
- Never put `modelId` in `settings`: change a node's model with the `modelId` field.
- On success the answer lists the nodes created (with their refs and new ids), updated and deleted, and
  the connections added, removed and replaced. `"delivery":"sent"` means the change has left for the
  page. `"delivery":"unconfirmed"` means the connection dropped while sending: it is sent again
  automatically when the runtime reconnects, so run `read` in a moment to check before you build on it.
- Some models narrow their settings to what the connected inputs allow (an aspect ratio becoming Adaptive
  once a start frame is wired, for example), and a value a model can't take falls back to its default.
  `apply` makes the same change the editor would and lists it under `adjusted`, with the node and the
  setting keys. Read it before assuming a value you set stuck.
- Everyone with the page open sees you as a collaborator: your logo and name in their list, and a frame
  around the nodes you just changed. Your changes arrive as you make them. Tell the user what you
  changed.
- A node someone else is working on is refused with their name ("Hero is being edited by Alex Rivera."),
  and nothing in that batch is written. Leave that node alone, or ask the user to check with them. The
  user's own selections never block you.

### Files the user gives you

To put a file the user attached or pointed you to on the page, upload it, then add it as an import node:
1. Call `create_upload_link` with the file's type and size, PUT the bytes to the link, then call it again
   with `upload_id` until it returns the URL.
2. Add one import node per file: `{"op":"add-node","ref":"photo","type":"import","name":"Beach","asset":{"id":"<upload_id>"}}`.
   Wire it like any node. Only uploads you made this way can be imported.

## Step 6: run nodes and wait for the results

Running spends the user's credits. Run only what the user asked for, after `apply` (and `read`, if you
are unsure) shows every node you run has its inputs connected.

```
node ~/.imagine/canvas-agent.mjs run --nodes <node id>,<node id> [--count 2]
```

- `run` works like the editor's Run button: it runs the nodes you name, using their connected inputs as
  they are. `--count` runs them more than once (1 to 10). Everyone with the page open sees the loading
  placeholders at once.
- Editing nodes (Blur, Crop, Levels, Filters, Resize, Extract Video Frame, Video Trimmer) run on our servers
  as part of the run that needs them, each for 1 credit. Run one on its own (`run --nodes <its id>`) to see
  its result: the runtime wires a Preview to it, listed in the answer's `addedPreviews`.
- Combine Text, Text Splitter, Router and the iterators are worked out by the runtime after every `apply`
  and before every run, so their outputs are current without an editor open.
- On success it prints `"status":"started"` and, for each node, the `taskIds` its results wait on.
- Then wait for the results:

```
node ~/.imagine/canvas-agent.mjs wait [--nodes <node id>,…] [--timeout 90]
```

  `wait` prints each node's `status`: `done` with the result `urls`, `failed` with a `reason`, or
  `running`. It waits at most `--timeout` seconds (90 by default, up to 600); while a node is still
  `running`, call `wait` again. A video can take several minutes. The results land on the page either way:
  an open editor tab writes them, and with no tab open the runtime does.
- `run` refuses with `"status":"refused"`, a `message` and, when the planner refused, `refusals` (each a
  node, its name and the reason). Nothing is run then. Tell the user the reason in plain words:
  - A node is missing a required connection, its prompt is too long for its model, an input is still
    generating or failed, or a model or run size needs a higher plan: fix it with `apply` if you can,
    otherwise tell the user what is needed.
  - "... is drawn in the editor": a Compositor, or a Video Editor that was never saved, feeds the run.
    Only the editor can draw those, so do not try to work around it. Call `open_project_in_browser` with
    the `org_id`, `project_id` and `page_id`, a `reason` that names the node and what to do there, and the
    node's name as `node_name`; or leave that node out if the user prefers.
  - "... hold files that were never uploaded": call `open_project_in_browser` with a `reason` asking the
    user to run those nodes once from the editor, or leave them out.
  - "This session has no folder for generations": the session was started without a folder. Ask the user
    to start you from the editor's Open in Agent menu, which passes it.
  - Rate limited, or not enough credits: tell the user. Out of credits, the nodes show an upgrade action.
  - "still being sent by an earlier run": wait a moment and run again.

## Comments

Comments are pins on the page with threads of replies; you read and write them with the `manage_flow_comments`
tool, not the runtime. The runtime tells you where nodes are:

- To comment on a node, run `read`: each node has a `commentAnchor`, the point just right of its top-right corner.
  Pass its `x` and `y` to `manage_flow_comments` (kind `comment`, action `create`) with the page's `page_id`.
- To say which node each open comment is about, list them (kind `thread`, action `list`), then pass their pins to
  the runtime:

```bash
node ~/.imagine/canvas-agent.mjs locate '[{"id":"<comment_id>","x":<x>,"y":<y>}]'
```

  Each pin comes back with the node it sits on or is next to (`nodeId`, `nodeName`), or `null` when it is on empty
  canvas.
- A typical loop: read the open threads, fix what they ask on the page, reply in each thread (kind `comment`, action
  `reply`) saying what you changed, and resolve a thread (kind `thread`, action `resolve`) only when the user agrees.

## Other commands

- `nodes [type]`: what each node type does for you, its settings and its inputs (see Step 4).
- `status`: whether the runtime is connected, and when its session ends.
- `stop`: leave the page when you are done.

## When something fails

Every command but `allow` prints one JSON object. On failure it has `"status":"error"` and a message to act on.
- "not running": call `start_canvas_agent` and run `start` again.
- "session ended": a session lasts up to 8 hours. Get a new code and start again.
- A network error from `start` or the download: this code environment can't reach our servers. The hosts
  in `networkHosts` must be allowed, for every request method where a sandbox allows hosts by name (Codex
  cloud): the runtime sends POST requests and opens WebSockets. On claude.ai, an organization admin
  allows them in the code execution network settings; or the user can use a client that runs code on
  their own machine, such as Claude Code or Cursor.
- Node can't find `~/.imagine/canvas-agent.mjs`, or the file fails to load: install it again (Step 1).
- `read` says "not running" right after a successful `start`: this environment stops background
  processes between commands, so the canvas runtime can't work here yet. Tell the user.
- A message about Node: the runtime needs Node 22 or newer.
- `apply` says the page room is not connected: the runtime is reconnecting. Try again in a few seconds.

## What only the user can do

Google Drive Import, Export and Creative Analyzer need the user in the editor (a file picker, a download,
a wizard). Compositor and Video Editor are drawn in the editor. When the user asks for one of these, call
`open_project_in_browser` with the `org_id`, `project_id` and `page_id`, a `reason` that says in one or two
plain sentences why it happens in the editor and what to press there, and the node's name as `node_name`
when it is one node. A card with an Open in editor button appears in the chat. Then let them do that step.
