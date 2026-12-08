# Butterfly copy deck
# Edit the text under each @field. Do not change the @field lines.
# Then: python3 copydeck.py apply butterfly.json copy.md

============================================================
# meta

#   (big headline, top left)
@title
It's protocols all the way down

#   (one line under the title)
@subtitle
Five protocols that shaped journalism, sorted by who got to write them — so far.

@credit
Graphic: Justin Bank (Built and Designed with Claude and Gemini)

============================================================
# root

#   (monospace, right of the grey stub. keep it short)
@root.line1
ARPANET, 1969

@root.line2
TCP/IP, 1983

============================================================
# meta

#   (the three lines under the rule at the bottom)
@legend1
Grey: journalism · Black: someone else · Green: anyone · Orange: a platform

@legend2
Dashed: still being written

============================================================
# wire

@wire.node1.short
AP, 1846

@wire.node1.label
AP pools the wire, 1846

@wire.node2.short
SCOTUS, 1879

@wire.node2.label
Phillips Code: SCOTUS, 1879

@wire.story.heading
The wire and the copy

#   (shows in the side panel of the interactive version, not on the static image)
@wire.story.body
In 1846 five New York papers could not afford the telegraph alone, so they split the cost of rushing war news to the wire. That pool became the Associated Press. Journalism never owned the wire. It owned the copy — the conventions for what went over it. Telegraph companies charged by the word, so in 1879 AP's Walter P. Phillips compiled a shorthand for press dispatches. SCOTUS is in the first edition; POTUS came out of the same code. Then the 'copy' cut a deal with the 'wire.' AP and Western Union ran as allies for decades, Congress spent forty years arguing over whether the pair was a monopoly, and AP's closed membership held until the Supreme Court forced it open in 1945.

============================================================
# face

@face.node1.label
:-)  1982

@face.node2.label
176 emoji for Japanese phones, 1999

@face.node3.label
Unicode adopts emoji, 2010

@face.story.heading
The face

@face.story.body
Scott Fahlman proposed :-) on a Carnegie Mellon message board in 1982, so readers could tell a joke from a complaint. Shigetaka Kurita drew 176 emoji for NTT DoCoMo phones in 1999. Since Unicode adopted emoji in October 2010, a standards committee decides which faces the world can send. My daughter's 💀 included.

============================================================
# crawler

@crawler.node1.label
robots.txt, 1994

@crawler.node2.label
The Post's first SEO editor, 2010

@crawler.node3.label
AI crawlers blocked, 2023

@crawler.story.heading
The crawler

@crawler.story.body
robots.txt let a site tell crawlers what to skip. Search turned the crawler into a newsroom's most important reader and signal to tune for audience growth. By 2010 newsrooms were hiring editors to write for it. I was one of them. When OpenAI released GPTBot in August 2023, that same one-line file became the first consent signal of the AI era. The New York Times, Reuters and CNN were among the early blockers.

============================================================
# feed

@feed.node1.label
RSS, 1999

@feed.node2.label
Podcasts reach iTunes, 2005

@feed.node3.label
Google kills Reader, 2013

@feed.story.heading
The feed

@feed.story.body
RSS let anyone subscribe to a site without asking permission. Podcasts rode it into iTunes in 2005. Even when Google shut down Reader in 2013, RSS kept going. And  “wherever you get your podcasts” is still that openness talking. It is the one open protocol here that still pays the people who use it.

============================================================
# copy

@copy.node1.label
Markdown, 2004

@copy.node2.label
llms.txt, 2024 · AGENTS.md, 2025

#   (sits right of the dashed green line. long text collides with the Markdown label)
@copy.end_note
Whose stylebook?

@copy.story.heading
The copy

@copy.story.body
Markdown started in 2004 as John Gruber's plain-text shorthand for writing the web, with Aaron Swartz — who had helped write RSS 1.0 as a teenager — as his tester. Twenty years on it is the format agents read. llms.txt (2024) hands an agent a markdown map of a site. AGENTS.md (2025) went to the Linux Foundation alongside MCP. In 2026 Cloudflare began serving markdown to agents because a page can cost about 80% fewer tokens than its HTML. Time started putting ads in its markdown. Clean, consistent, styled text is home turf for a newsroom. Which is a giant easter egg of an opening for the industry as that format's stylebook gets written right now.

============================================================
# agent

@agent.node1.label
MCP, 2024

@agent.zoom.header
ZOOM · HOW A RULE REACHES YOUR DESK

@agent.zoom.tick1.l1
Nov. 24

@agent.zoom.tick1.l2
Google posts

@agent.zoom.tick2.l1
Dec. 10

@agent.zoom.tick2.l2
Or it breaks

@agent.zoom.tick3.l1
Feb. 1

@agent.zoom.tick3.l2
MCP or CLI

@agent.zoom.tick4.l1
April 1

@agent.zoom.tick4.l2
Metered

@agent.story.heading
The door

@agent.story.body
MCP, open-sourced by Anthropic in November 2024 and handed to the Linux Foundation in December 2025, is how agents reach tools and data. The protocol is open. The doors built on it do not have to be. On Nov. 24 Google said that from Feb. 1, 2027 agents must reach Workspace through its MCP servers or command line instead of its APIs, and that from April 1 use above a daily free allowance gets billed. The browser bar was a door anyone could open. These come with meters.

