---
name: design-review
description: Review a design system, or a page built with one, for the mistakes AI assistants actually made most often in five months of real design-system work. Use before calling a component, a token change, a page or its documentation done. Twelve checks, most common mistake first, each with a pass rule a person can apply without writing code.
---

# Design review: the mistakes that actually happened

These checks come from counting the last five months (July to December) of about eight months of real work on one large
design system built with AI assistants: about 700 dated entries in its decision record, each read (up to its first
4,000 characters) by two different AIs. The checks are in order of how common each kind of mistake was, with both
readers' counts added together. The mistakes people usually worry about (made-up names, hand-typed values, rebuilt
components) were real but rare. The common ones were records that no longer matched the work, checks that got it wrong
or saw less than they said, and layouts that broke.

What this review doesn't cover: 17 to 24 percent of the mistakes, depending on the reader, were kinds no check here
looks for. Most were in the tools and the process around the work (misreading how a tool behaves, a skipped step, a
bug in a script) rather than in the design itself; a few were copy changed from its source.

## How to run it

- **Give the reviewer the real thing:** the design file or its export, the code or the page, the documentation, and
  pictures of the page at the widths people use. A check you cannot look at is reported as **NOT CHECKED**, never as
  PASS.
- **Answer every check** with one line: `PASS`, `FAIL: <what and where>`, or `NOT CHECKED: <what was missing>`.
- **Name the evidence.** Each FAIL points at the place (file, layer, line or picture) a person can open.
- **An action you can't take here** (pressing Tab, switching a variant): judge it from the code that drives it, and
  say that you did. If there is no code either, it is NOT CHECKED.
- **Change nothing while reviewing.** List what fails; fixing is a separate step.
- **Check 6 (taste) is a step, not a check.** It cannot be passed by reading files. Report whether it was done.

## The checks, most common mistake first

### 1. Records: the documentation matches the work as it is now
- **What went wrong:** after colours changed, the contrast table on the colour page was left as it was. 11 of its 21
  rows no longer matched the colours.
- **How to look:** pick at least five facts the documentation states (a value, a ratio, a count, a list of parts, a
  rule) and check each against the real thing. For a contrast ratio, measure it with any contrast checker.
- **Pass rule:** at least five facts the documentation states, each checked against the real thing, are all true
  today. One false fact fails the check.

### 2. Checks: every "pass" says what it looked at, and was shown able to fail
- **What went wrong:** a sweep of the documentation came back clean after reading 2,240 of the file's 10,201 texts,
  because it never looked inside placed components, where nearly all the documentation lived. Elsewhere, two check
  runs reported PASS while about a quarter of each had never run. Both reports looked exactly like full ones.
- **How to look:** read any check report you are relying on, whether a person, a plugin or an AI wrote it, and the
  output it points to.
- **Pass rule:** the report says how many things it looked at, that number is all of them, it shows the output of a run
  where the check failed on a fault planted on purpose, and its verdict matches what you can see for yourself. A report
  missing any of these is not a pass. No report at all is NOT CHECKED.

### 3. Sizes: it works at every width people use
- **What went wrong:** two buttons fitted their row at phone width, but their labels did not fit the buttons, so the
  text ran over the next button. Nothing overflowed the row, so no automated check saw it. The owner did.
- **How to look:** view it at phone width (320 and 390), tablet (768), a laptop (1280 and 1440, at full height), a
  short laptop window (1280 by 520) and a wide screen (1920).
- **Pass rule:** at every width, every label sits inside its control, nothing overlaps, nothing is cut off at the
  left or right edge, and the page never scrolls sideways. Content carrying on below the bottom of the window is
  normal scrolling, not a fault. In the short window, what sticks, pins, shows or sits side by side matches the same
  width at full height.

### 4. States: every state can be told apart, and switching keeps your work
- **What went wrong:** the owner reported that a button's focus and default states looked the same. Behind it were
  three separate causes, and two more states had collapsed into each other.
- **How to look:** put every state the component has side by side (default, hover, focus, pressed, selected,
  disabled, error). A button is always pressed at some point, whether or not anyone designed it. Switch each variant
  or mode once on a placed copy.
- **Pass rule:** no state looks like the default, states that mean different things (selected, disabled, error) don't
  look alike, and switching a variant keeps the text and settings you gave it.

### 5. Roles: each part is used for the job its documentation gives it
- **What went wrong:** the simplest version of a hero shipped its page title in a third-level heading style. The style
  was real and correct; it was in the wrong place.
- **How to look:** for each colour, text style and component on screen, read its "for" and "not for" lines.
- **Pass rule:** every use matches a "for" line and no "not for" line, including counted rules such as "one primary
  button per section".

### 6. Taste: the owner has seen it at full size (a step, not a check)
- **What went wrong:** a whole page was declared complete and verified from the builder's own screenshots, and was
  rejected outright the same day as one of the worst pages ever designed. Passing its own checks said nothing about
  whether it would be accepted.
- **How to do it:** show the person whose taste decides it the real thing at full size, on desktop and phone, with
  real content, before calling it done. Thumbnails only prove something exists.
- **Done when:** the person whose taste decides has seen it at full size, on desktop and phone, with real content, and
  their verdict is written down with who and when.
- **Report:** `DONE: <who, when, verdict>` or `NOT DONE`.

### 7. Access: people who don't see, hear or use a mouse can use it
- **What went wrong:** a link's focus ring was sized for its default label. With a longer label, the ring cut through
  the middle of the text. The owner found it by trying the state, not any check.
- **How to look:** a contrast checker on every text and its ground, and on the edges and focus indicators that show a
  control; the keyboard through every control (Tab between controls, arrow keys inside a group such as tabs or a
  menu); the picture list; captions or a transcript for any video or audio.
- **Pass rule:** text reaches 4.5:1 against its ground (3:1 if large: 24 px, or 18.7 px bold); the edges and focus
  indicators that show a control reach 3:1 against what is next to them; every enabled control can be reached and
  used with the keyboard and shows where you are; every picture that carries meaning has a text alternative; video
  and audio have captions or a transcript. Disabled controls are exempt from contrast and keyboard reach.

### 8. Names: every name used exists in the system
- **What went wrong:** two token renames never reached the documentation: the old names lived on in 17 documentation
  rows, callouts and headings across 13 pages, and in 20 component descriptions.
- **How to look:** list every token, style and component name the work uses, and find each in the system. After any
  rename, search for the old name everywhere.
- **Pass rule:** every name is found in the system, and an old name appears nowhere except in a dated note that records
  the rename.

### 9. Drift: design and code say the same thing
- **What went wrong:** the system's breakpoint said the header menu collapses at 1024 wide; the code collapsed it from
  1279 down, so at widths from 1025 to 1279 the code hid a menu the system said to show.
- **How to look:** pick at least five values that both the design file and the code hold (for example a colour, a
  space, a size, a breakpoint, a state) and read each from both.
- **Pass rule:** every value you compared, at least five that both the design file and the code hold, matches
  exactly. A kind of value one side doesn't have is not a mismatch.

### 10. Typed values: every colour, size and space comes from the system
- **What went wrong:** 6 of 74 colour tokens held a typed value instead of a link to the palette, which let two of
  them keep a drifted shade for a day.
- **How to look:** in the design file, every fill, stroke, text size and gap should show a token or style name, not a
  raw number. In code, look for colours and sizes typed outside the token file.
- **Pass rule:** no typed value where the system has a token for it. A value the system has no token for (a page's
  maximum width, say) is not a typed value. Artwork files (logos, icons, pictures) keep their own colours; this check
  covers what is built from the system.

### 11. Artwork: the real files, at their real shape
- **What went wrong:** 1,052 of an icon set's 1,813 icons drew two stroke weights inside the same icon at four of
  their five sizes, because a stroke setting reached only one path of each multi-path icon. They looked right at 24
  px, the one size anyone checked.
- **How to look:** compare each icon, logo and picture with its source file at the size it is used, and at more than
  one size.
- **Pass rule:** every piece of artwork is the source file, unchanged, at its own proportions, and the subject of
  every picture is still in its crop.

### 12. Parts: the library's own parts are used, not lookalikes
- **What went wrong:** two components drew their own call-to-action link by hand instead of placing the library's link
  button. The owner's point: change the button's style later, and these two would never follow.
- **How to look:** for anything that looks like a library part (a button, a card, a heading block), check that it is
  that part, not a copy or a hand-built twin.
- **Pass rule:** every element that looks like a library part is a placed copy of it.

## Report

End with a count: checks passed, failed and not checked, and the taste step done or not. A review with any FAIL or
NOT CHECKED, or with the taste step NOT DONE, is not done.
