---
name: design-review
description: Review a design system, or a page built with one, for the mistakes AI assistants actually made most often in five months of real design-system work. Use before calling a component, a token change, a page or its documentation done. Twelve checks in the order the mistakes were most common, each with a pass rule you can apply by eye, no code needed.
---

# Design review: the mistakes that actually happened

These checks come from counting the last five months (July to December) of about eight months of real work on one large
design system built with AI assistants: about 700 dated entries in its decision record, read twice by two different AIs. The order is how often each kind of
mistake happened. The mistakes people usually worry about (made-up names, hand-typed values, rebuilt components)
were real but rare. The common ones were layouts that broke, records that no longer matched the work,
and checks that got it wrong or saw less than they said.

## How to run it

- **Give the reviewer the real thing:** the design file or its export, the code or the page, the documentation, and
  pictures of the page at the widths people use. A check you cannot look at is reported as **NOT CHECKED**, never as
  PASS.
- **Answer every check** with one line: `PASS`, `FAIL: <what and where>`, or `NOT CHECKED: <what was missing>`.
- **Name the evidence.** Each FAIL points at the place (file, layer, line or picture) a person can open.
- **Change nothing while reviewing.** List what fails; fixing is a separate step.
- **Check 4 (taste) is a step, not a check.** It cannot be passed by reading files. Report whether it was done.

## The checks, most common mistake first

### 1. Sizes: it works at every width people use
- **What went wrong:** two buttons fitted their row at phone width, but their labels did not fit the buttons, so the
  text ran over the next button. Nothing overflowed the row, so no automated check saw it. The owner did.
- **How to look:** view it at phone width (320 and 390), tablet (768), a short laptop window (1280 by 520), a laptop
  (1440) and a wide screen (1920).
- **Pass rule:** at every width, every label sits inside its control, nothing overlaps, nothing is cut off at the
  left or right edge, and the page never scrolls sideways. Content carrying on below the bottom of the window is
  normal scrolling, not a fault; in the short window, what sticks, pins, shows or sits side by side matches the laptop.

### 2. Records: the documentation matches the work as it is now
- **What went wrong:** after colours changed, the contrast table on the colour page was left as it was. 11 of its 21
  rows no longer matched the colours.
- **How to look:** pick at least five facts the documentation states (a value, a ratio, a count, a list of parts, a
  rule) and check each against the real thing. For a contrast ratio, measure it with any contrast checker.
- **Pass rule:** at least five facts the documentation states, each checked against the real thing, are all true
  today. One false fact fails the check.

### 3. Checks: every "pass" says what it looked at, and was shown able to fail
- **What went wrong:** a sweep of the documentation came back clean after reading 2,240 of the file's 10,201 texts,
  because it never looked inside placed components, where nearly all the documentation lived. Elsewhere, two check
  runs reported PASS while about a quarter of each had never run. Both reports looked exactly like full ones.
- **How to look:** read any check report you are relying on, whether a person, a plugin or an AI wrote it.
- **Pass rule:** the report says how many things it looked at, that number is all of them, and the report shows the
  check catching a fault that was planted on purpose. A PASS without both is not a pass.

### 4. Taste: the owner has seen it at full size (a step, not a check)
- **What went wrong:** a whole page was declared complete and verified from the builder's own screenshots, and was
  rejected outright twelve minutes later as the worst page yet. Passing its own checks said nothing about whether it
  would be accepted.
- **How to do it:** show the person whose taste decides it the real thing at full size, on desktop and phone, with
  real content, before calling it done. Thumbnails only prove something exists.
- **Done when:** the person whose taste decides has seen it at full size, on desktop and phone, with real content, and
  their verdict is written down with who and when.
- **Report:** `DONE: <who, when, verdict>` or `NOT DONE`.

### 5. Roles: each part is used for the job its documentation gives it
- **What went wrong:** the simplest version of a hero shipped its page title in a third-level heading style. The style
  was real and correct; it was in the wrong place.
- **How to look:** for each colour, text style and component on screen, read its "for" and "not for" lines.
- **Pass rule:** every use matches a "for" line and no "not for" line, including counted rules such as "one primary
  button per section".

### 6. States: every state looks different, and switching keeps your work
- **What went wrong:** the owner reported that a button's focus and default states looked the same. Behind it were
  three separate causes, and two more states had collapsed into each other.
- **How to look:** put every state the component has side by side (default, hover, focus, pressed, selected,
  disabled, error). A button is always pressed at some point, whether or not anyone designed it. Switch each variant
  or mode once on a placed copy.
- **Pass rule:** no two states look the same, and switching a variant keeps the text and settings you gave it.

### 7. Access: people who don't see, hear or use a mouse can use it
- **What went wrong:** a link's focus ring was sized for its default label. With a longer label, the ring cut through
  the middle of the text. The owner found it by trying the state, not any check.
- **How to look:** a contrast checker on every text and ground pair, the Tab key through every control, and the
  picture list.
- **Pass rule:** body text reaches 4.5:1 and large text and controls 3:1; every control can be reached by Tab and
  shows where you are; every picture that carries meaning has a text alternative.

### 8. Drift: design and code say the same thing
- **What went wrong:** the system's breakpoint said the header menu collapses below 1024 wide; the code collapsed it
  below 1280, so on laptop widths in between the code hid a menu the design showed.
- **How to look:** pick at least five values that both the design file and the code hold (for example a colour, a
  space, a size, a breakpoint, a state) and read each from both.
- **Pass rule:** every value you compared, at least five that both the design file and the code hold, matches
  exactly. A kind of value one side doesn't have is not a mismatch.

### 9. Artwork: the real files, at their real shape
- **What went wrong:** after a swap, more than half of an icon set rendered with two stroke weights inside the same
  icon. It looked almost right at the one size anyone checked.
- **How to look:** compare each icon, logo and picture with its source file at the size it is used, and at more than
  one size.
- **Pass rule:** every piece of artwork is the source file, unchanged, at its own proportions, and the subject of
  every picture is still in its crop.

### 10. Typed values: every colour, size and space comes from the system
- **What went wrong:** 6 of 74 colour tokens held a typed value instead of a link to the palette, which let two of
  them keep a drifted shade for a day.
- **How to look:** in the design file, every fill, stroke, text size and gap should show a token or style name, not a
  raw number. In code, look for colours and sizes typed outside the token file.
- **Pass rule:** no typed value where the system has a token for it. A value the system has no token for (a page's
  maximum width, say) is not a typed value. Artwork files (logos, icons, pictures) keep their own colours; this check
  covers what is built from the system.

### 11. Names: every name used exists in the system
- **What went wrong:** two token renames never reached the documentation: the old names lived on in 17 documentation
  rows across 13 pages and in 20 component descriptions.
- **How to look:** list every token, style and component name the work uses, and find each in the system. After any
  rename, search for the old name everywhere.
- **Pass rule:** every name is found in the system, and an old name appears nowhere.

### 12. Parts: the library's own parts are used, not lookalikes
- **What went wrong:** two components drew their own call-to-action link by hand instead of placing the library's link
  button. The owner's point: change the button's style later, and these two would never follow.
- **How to look:** for anything that looks like a library part (a button, a card, a heading block), check that it is
  that part, not a copy or a hand-built twin.
- **Pass rule:** every element that looks like a library part is a placed copy of it.

## Report

End with a count: checks passed, failed and not checked, and the taste step done or not. A review with any FAIL or
NOT CHECKED is not done.
