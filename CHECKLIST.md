# Design review checklist

Most common mistake first. Answer each: PASS, FAIL (where), or NOT CHECKED (what was missing).
Generated from skill/design-review/SKILL.md, which has a real example for each check.

- [ ] **1. Sizes: it works at every width people use**  
      At every width, every label sits inside its control, nothing overlaps, nothing is cut off at the left or right edge, and the page never scrolls sideways. Content carrying on below the bottom of the window is normal scrolling, not a fault; in the short window, what sticks, pins, shows or sits side by side matches the laptop.
- [ ] **2. Records: the documentation matches the work as it is now**  
      At least five facts the documentation states, each checked against the real thing, are all true today. One false fact fails the check.
- [ ] **3. Checks: every "pass" says what it looked at, and was shown able to fail**  
      The report says how many things it looked at, that number is all of them, and the report shows the check catching a fault that was planted on purpose. A PASS without both is not a pass.
- [ ] **4. Taste: the owner has seen it at full size (a step, not a check)**  
      The person whose taste decides has seen it at full size, on desktop and phone, with real content, and their verdict is written down with who and when.
- [ ] **5. Roles: each part is used for the job its documentation gives it**  
      Every use matches a "for" line and no "not for" line, including counted rules such as "one primary button per section".
- [ ] **6. States: every state looks different, and switching keeps your work**  
      No two states look the same, and switching a variant keeps the text and settings you gave it.
- [ ] **7. Access: people who don't see, hear or use a mouse can use it**  
      Body text reaches 4.5:1 and large text and controls 3:1; every control can be reached by Tab and shows where you are; every picture that carries meaning has a text alternative.
- [ ] **8. Drift: design and code say the same thing**  
      Every value you compared, at least five that both the design file and the code hold, matches exactly. A kind of value one side doesn't have is not a mismatch.
- [ ] **9. Artwork: the real files, at their real shape**  
      Every piece of artwork is the source file, unchanged, at its own proportions, and the subject of every picture is still in its crop.
- [ ] **10. Typed values: every colour, size and space comes from the system**  
      No typed value where the system has a token for it. A value the system has no token for (a page's maximum width, say) is not a typed value. Artwork files (logos, icons, pictures) keep their own colours; this check covers what is built from the system.
- [ ] **11. Names: every name used exists in the system**  
      Every name is found in the system, and an old name appears nowhere.
- [ ] **12. Parts: the library's own parts are used, not lookalikes**  
      Every element that looks like a library part is a placed copy of it.
