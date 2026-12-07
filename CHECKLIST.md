# Design review checklist

Most common mistake first. Answer each: PASS, FAIL (where), or NOT CHECKED (what was missing); for 6, the taste step, DONE or NOT DONE.
Generated from skill/design-review/SKILL.md, which has a real example for each check.

- [ ] **1. Records: the documentation matches the work as it is now**  
      At least five facts the documentation states, each checked against the real thing, are all true today. One false fact fails the check.
- [ ] **2. Checks: every "pass" says what it looked at, and was shown able to fail**  
      The report says how many things it looked at, that number is all of them, it shows the output of a run where the check failed on a fault planted on purpose, and its verdict matches what you can see for yourself. A report missing any of these is not a pass. No report at all is NOT CHECKED.
- [ ] **3. Sizes: it works at every width people use**  
      At every width, every label sits inside its control, nothing overlaps, nothing is cut off at the left or right edge, and the page never scrolls sideways. Content carrying on below the bottom of the window is normal scrolling, not a fault. In the short window, what sticks, pins, shows or sits side by side matches the same width at full height.
- [ ] **4. States: every state can be told apart, and switching keeps your work**  
      No state looks like the default, states that mean different things (selected, disabled, error) don't look alike, and switching a variant keeps the text and settings you gave it.
- [ ] **5. Roles: each part is used for the job its documentation gives it**  
      Every use matches a "for" line and no "not for" line, including counted rules such as "one primary button per section".
- [ ] **6. Taste: the owner has seen it at full size (a step, not a check)**  
      The person whose taste decides has seen it at full size, on desktop and phone, with real content, and their verdict is written down with who and when.
- [ ] **7. Access: people who don't see, hear or use a mouse can use it**  
      Text reaches 4.5:1 against its ground (3:1 if large: 24 px, or 18.7 px bold); the edges and focus indicators that show a control reach 3:1 against what is next to them; every enabled control can be reached and used with the keyboard and shows where you are; every picture that carries meaning has a text alternative; video and audio have captions or a transcript. Disabled controls are exempt from contrast and keyboard reach.
- [ ] **8. Names: every name used exists in the system**  
      Every name is found in the system, and an old name appears nowhere except in a dated note that records the rename.
- [ ] **9. Drift: design and code say the same thing**  
      Every value you compared, at least five that both the design file and the code hold, matches exactly. A kind of value one side doesn't have is not a mismatch.
- [ ] **10. Typed values: every colour, size and space comes from the system**  
      No typed value where the system has a token for it. A value the system has no token for (a page's maximum width, say) is not a typed value. Artwork files (logos, icons, pictures) keep their own colours; this check covers what is built from the system.
- [ ] **11. Artwork: the real files, at their real shape**  
      Every piece of artwork is the source file, unchanged, at its own proportions, and the subject of every picture is still in its crop.
- [ ] **12. Parts: the library's own parts are used, not lookalikes**  
      Every element that looks like a library part is a placed copy of it.
