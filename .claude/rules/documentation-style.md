---
paths:
  - "**/*.md"
---

# Documentation style (Google developer documentation style guide)

Project documentation follows the
[Google developer documentation style guide](https://developers.google.com/style).
This file is the condensed, actionable subset. When this file and the upstream
guide disagree, the upstream guide wins; when the upstream guide and a
project convention disagree, the project convention wins.

**Applies to:** Markdown in `.claude/rules/`, README files, Python docstrings, `argparse`
help text, code comments intended for readers, commit messages, and PR
descriptions.

**Full page index:** each section of the upstream guide is fetchable as plain
text at `https://developers.google.com/style/<page>.md.txt` (for example,
`headings.md.txt`, `word-list.md.txt`, `code-syntax.md.txt`).

## Highlights

- Write in second person: *you*, not *we* or *the user*.
- Use active voice; make clear who performs the action.
- Use present tense.
- Use sentence case for every title and heading.
- Put conditions before instructions.
- Use serial (Oxford) commas.
- Put code-related text in code font; put UI elements in bold.
- Write descriptive link text; never *click here*.
- Use unambiguous date formats.
- Write accessibly and inclusively.

## Voice and tone

Aim for conversational, friendly, and respectful, like a knowledgeable colleague.
Avoid buzzwords, jargon, cutesiness, pop-culture references, and exclamation
points. Don't use *please* in instructions. Don't use *simply*, *easily*,
*quickly*, or *just* to describe a task; what is simple for you may not be
simple for the reader.

| Too informal | Just right | Too formal |
|---|---|---|
| Then just garbage-collect and you're golden. | To clean up, call the `collectGarbage` method. | Completion of the task requires executing an automated memory management function. |

## Language and grammar

- **Second person.** Address the reader as *you*. Reserve *user* for the user of
  the software the reader is building. Use *we* only for the authoring
  organization, and only when the antecedent is clear.
- **Active voice.** Passive voice is acceptable to emphasize an object, to
  de-emphasize an actor, or when responsibility is irrelevant.
- **Present tense.** Use *will* only for genuinely future events. Avoid *would*.
- **Contractions.** Use common two-word contractions, especially negations
  (*isn't*, *don't*, *can't*) &mdash; readers skim past a standalone *not*.
- **Articles.** Never drop *a*, *an*, or *the* for brevity, including in
  headings. Write "Create a VM instance", not "Create VM instance".
- **Pronouns.** Use singular *they*. Follow demonstratives with a noun: "Set this
  value to true", not "Set this to true". Keep optional *that* and *which*.
- **Anthropomorphism.** Don't give software human qualities. A delimiter
  *specifies*; it does not *tell* or *see*.
- **Sentence structure.** Lead with the condition or goal:
  - Recommended: "To delete the document, click **Delete**."
  - Not recommended: "Click **Delete** if you want to delete the document."
- **Possessives.** Don't form possessives from product names, feature names, or
  code items. Write "the `wordCount` method's return value", not
  "`wordCount`'s return value".

## Word choice for requirements

Ambiguity about whether an action is required is the most common documentation
defect. Choose the auxiliary verb deliberately.

| Meaning | Use | Example |
|---|---|---|
| Required | *must*, or an imperative | You must have the Editor role. |
| Recommended | *We recommend* | We recommend using a strong password. |
| Optional | *can* | You can also view logs in the console. |
| Possible outcome | *might* | The process might take 30 minutes. |
| Expected outcome | state it directly | The process returns 10 items. |

Avoid *should* &mdash; it blurs required and optional. Avoid *may* except in legal or
policy text. Avoid *could* and *would*; use *can*.

## Timeless documentation

Document the product as it works now. Don't anchor text to a moment in time and
don't pre-announce unreleased features.

Avoid: *currently*, *at present*, *as of this writing*, *now*, *new*, *newer*,
*latest*, *old*, *older*, *existing*, *soon*, *eventually*, *does not yet*,
*in the future*.

- Recommended: "The following options aren't supported:"
- Not recommended: "The following options aren't currently supported:"

Time-stamped content (release notes, blog posts, ADR notes) is exempt.

## Excessive claims

Don't make claims that data can't verify or that an incident would invalidate.
Avoid *best*, *simplest*, *fastest*, *never*, *always*, *ensure*, and *guarantee*.
Prefer "helps with security" or "is designed for security" over "is secure".

## Write for a global audience

- Keep sentences under about 26 words.
- Use simple verbs: *use*, not *utilize* or *leverage*; *start*, not *commence*.
- Avoid phrasal verbs where a single verb works ("This document uses", not
  "This document makes use of").
- Add helper words that casual English drops: *then*, *that*, *of*.
  - Recommended: "If the key isn't found, then the default value is returned."
- Repeat a word when redundancy improves clarity.
- Use the same term for the same concept everywhere. Don't use one word for two
  meanings (watch *once*, *since*, *as*).
- Avoid idioms, humor, seasons, and culturally specific references.
- Define abbreviations on first use, in italics: *Border Gateway Protocol* (*BGP*).
  Don't spell out *API*, *HTML*, *URL*, *REST*, *AI*, *PDF*, *SQL*, or unit
  abbreviations.
- Don't use *i.e.*, *e.g.*, *etc.*, *via*, *vs.*, or internet slang (*tl;dr*).

## Accessibility

- Never use directional language: no *above*, *below*, *left-hand side*.
  Use *preceding*, *following*, *earlier*, *later*, or name the element.
- Refer to controls by label, not by appearance: "Click **Save**", not
  "Click the disk icon".
- Don't convey meaning by color, size, or position alone.
- Give every image an `alt` attribute; use `alt=""` for decorative images.
- Don't put new information only in an image, table symbol, or diagram.
- Don't use images of text, code, or terminal output. Use real text.
- Introduce tables and interactive elements in the preceding sentence; screen
  readers don't always preannounce them.
- Use a heading hierarchy with no skipped levels and no empty headings.
- Don't force line breaks inside sentences or paragraphs.
- Avoid exclamation marks, question marks, and semicolons; not all screen
  readers announce them.

## Inclusive language

Don't use ableist, gendered, or violent terms.

| Don't use | Use instead |
|---|---|
| sanity check | quick check, confidence check |
| crazy, insane | complicated, baffling, unexpected |
| cripple | slow down, degrade |
| dummy variable | placeholder |
| blacklist / whitelist | denylist, blocklist / allowlist, safelist |
| master / slave | primary / replica, controller / worker, leader / follower |
| man-hours, manpower | person-hours, staff, workforce |
| grandfathered | exempt, legacy |
| native (feature) | built-in |
| first-class citizen | describe the actual capability |
| brown bag | learning session |
| war room | incident-management team |
| STONITH | fence failed nodes |

For an established term whose replacement would confuse readers, name it once in
parentheses on first mention, then use the inclusive term throughout: "add them
to an allowlist (sometimes called a *whitelist*)". If the term appears literally
in code, use it only in code font and in direct reference to the code item.

Where an inclusive replacement exists, use it in prose and reserve the literal
term for code font and direct references to a code item.

## Headings and titles

- Use sentence case. No terminal period. No numbering for sequence.
- Task-based heading: start with a bare infinitive &mdash; "Create an instance", not
  "Creating an instance".
- Conceptual heading: use a noun phrase &mdash; "Migration to Google Cloud".
- Avoid *-ing* verbs as the first word (exceptions: *Billing*, *Pricing*).
- One level-1 heading per page, used once.
- No links in headings. Add a descriptive noun to any code item in a heading.
- To introduce a group of subsections, write "The following sections describe…",
  not "This section".

## Lists

- Numbered list for sequences; bulleted list for non-sequences; description list
  for term/definition pairs.
- Never use a list for a single item.
- Introduce a list with a complete sentence, not a sentence fragment the items
  complete.
  - Recommended: "Use the button for any of the following purposes:"
  - Not recommended: "Use the button to:"
- Keep items parallel in structure.
- Capitalize the first word of each item. End with a period *unless* the item is
  a single word, has no verb, is entirely code font, or is entirely link text.
- Don't end a list with *etc.* or *and so on*. Reframe the introduction so the
  list reads as non-exhaustive.

## Procedures

- One action per step; make the first sentence of each step an imperative.
- State location before action: "In the Google Cloud console, go to the
  **Monitoring** page."
- State goal before action: "To start a new document, click **File > New**."
- Prefix optional steps with `Optional:` &mdash; not `(Optional)`.
- Write a single-step procedure as one bullet, not a one-item numbered list.
- Avoid "run the following command"; describe what the command does.
- Order within a complex step: action, command, placeholder explanations,
  command detail, output, result.

## Notices

Use sparingly; readers skip them. Never stack two in a row.

- **Note** &mdash; useful but not required to succeed.
- **Caution** &mdash; proceed carefully.
- **Warning** &mdash; don't do this, or the step is irreversible.

Don't use a note for a cross-reference, a prerequisite, or anything the reader
needs in order to succeed. Prerequisites go before the step.

## Code and commands

Put in code font: filenames, paths, directories, class names, method names,
attribute names and values, data types, enum names, environment variables,
HTTP verbs, HTTP status codes (`400 Bad Request`), IP addresses, port numbers,
query parameters, command output, CLI utility names, keywords, placeholders,
SQL identifiers and keywords, and literal text the reader types.

Keep in ordinary font: product names, service names, organization names, domain
names in prose, and URLs the reader opens in a browser.

- Add a noun after a code item; never inflate or inflect it.
  - Recommended: "The `ADDRESS` constant is defined in the `settings.py` file."
  - Not recommended: "`ADDRESS`'s value is defined in `settings.py`."
- Don't use a code item as a verb: "To add the data, send a `POST` request",
  not "`POST` the data".
- Refer to a file type by name, not extension: "a Python file", not "a `.py` file".
- Introduce every code sample with a complete sentence; use a colon when the
  sample follows immediately.
- Wrap code at 80 characters. Mark omitted code with a comment in the sample's
  own language, not with `...`.
- Introduce output with "The output is similar to the following:".
- Use separate code blocks for input and output.

### Placeholders

Use uppercase with underscores, and explain every placeholder on first use.

For one placeholder:

> Replace <var>BUILD_ID</var> with the ID of the build.

For two or more, introduce the list with "Replace the following:" and give each
entry a lowercase description after a colon, in the order they appear.

Never include a possessive adjective (`MY_API_NAME`, `YOUR_API_NAME`).

### Command syntax

- Square brackets mark optional arguments; braces with pipes mark mutually
  exclusive arguments; `...` marks repeatable arguments.
- Keep those characters out of copy-paste examples &mdash; they break the command.
  Prefer removing optional arguments and linking to the command reference.
- Use ` \` for line continuation and indent continuation lines by four spaces.

## Linking

- Link text is either the exact page title or a descriptive phrase. Put the
  important words first.
- Never use *click here*, *this document*, *read this*, or a bare URL as link text.
- Use the standard introduction: "For more information, see X." or
  "For more information about Y, see X." Use *about*, not *on*.
- Include the abbreviation inside the link text: "[Google Kubernetes Engine
  (GKE)](…)", not "[Google Kubernetes Engine](…) (GKE)".
- Include the noun in the link: "the [`--hostname` flag](…)", not
  "the [`--hostname`](…) flag".
- Put punctuation outside the link tags. Don't quote or italicize link text.
- Don't force links open in a new tab. Don't duplicate a link on one page.
- Flag unexpected behavior: downloads, `mailto:` links, and same-page anchors.

## Punctuation and formatting

- **Serial comma** in every series of three or more.
- **Colon** must follow a complete sentence. Lowercase the first word after it,
  unless it's a proper noun or heading.
- **Em dash** (`&mdash;`) with no surrounding spaces. Never use en dashes.
- **Hyphen** for number ranges (`5-10 minutes`) and for compound modifiers before
  a noun when needed for clarity. Don't hyphenate *-ly* adverbs.
- **Semicolons and ellipses**: avoid.
- **Quotation marks**: straight, never curly. Commas and periods go inside;
  punctuation goes outside when quoting a literal string.
- **Slashes**: avoid outside code. Don't write *and/or*.
- **Bold** only for UI elements and run-in headings. **Italic** for new terms,
  words as words, and abbreviation introductions. **Underline** only for links.
- **Exclamation points**: only inside code samples.

### Numbers, dates, and units

- Spell out zero through nine; use numerals for 10 and up.
- Always use numerals for versions, technical quantities, measurements,
  percentages, dimensions, and prices &mdash; even below 10 (`6 queries per second`).
- Spell out a number that starts a sentence, or rewrite the sentence.
- Use commas in numbers of four or more digits: `2,000 vertices`.
- Percentages: `40%`, no space. Dimensions: `192x192`, no spaces.
- Spell out months and days; use a four-digit year: `January 19, 2017`. If you
  must use numerals, use ISO `YYYY-MM-DD`. Never use slashed dates.
- Times: 12-hour clock, `3:45 PM`, space before `AM`/`PM`.
- Avoid seasons; use months or quarters.
- Nonbreaking space between a number and its unit (`64&nbsp;GB`), but no space
  before `%`, `°`, or a currency symbol.
- Repeat the unit across a range and use *to*: `-40° C to 85° C`.
- Match the technology: don't write `MB` when you mean `MiB`.

## Examples and test data

Never use real domains, addresses, names, phone numbers, or any PII.

- Domains: `example.com`, `example.org`, `example.net`.
- Company: Example Organization.
- Given names: Alex, Amal, Ariel, Dana, Hao, Izumi, Kai, Kiran, Lee, Nur, Quinn,
  Rosario, Sasha, Taylor, Yuri. Surnames are a single initial: `Quinn N.`
- IPv4: `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`. IPv6: `2001:db8::/32`.
- Phone numbers: `800-555-0100` through `800-555-0199`.
- Project names: meaningful and descriptive. Never `foo`, `bar`, or `baz`.

## Third-party content

Don't copy text, images, or code from other sources. Paraphrase and link instead.
If a source document must appear verbatim, quote it once in the README under a clearly
marked heading and describe it in your own words everywhere else.

## Applying this in the project

- **Docstrings.** Follow the Google docstring format described in
  [the Python code style rules](python-style.md). Describe what the code does, in
  present tense and third person: "Returns the highest scores, best first."
  For parameters, start with *The* or *A*; for booleans, use "True if &hellip;; false
  otherwise." Document the exceptions raised, and any precondition the caller must meet.
- **README.** It's the front door for a reader who has never seen the repo. Lead with
  what the program does, then how to set it up and run it.
- **Explaining design choices.** Say why an approach is chosen before saying how it
  works, and name the case that motivates it rather than gesturing at it. Keep those
  explanations in the module docstring, next to the code they describe.
- **CLI help.** Write the `argparse` description as a complete sentence in present
  tense. Write each argument's `help` as a phrase that finishes "This option &hellip;".
- **Example data.** Use realistic values from the project's own domain. Never `foo`,
  `bar`, or `baz`. Use the example domains and reserved IP ranges listed earlier on this
  page.
