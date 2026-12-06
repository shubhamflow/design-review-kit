# Components

The library's code is `components.css`; pages link it and never restyle a component.

## Button
- **For:** an action. **Not for:** navigation links or body text.
- **Primary:** Coral fill, Ink label. One primary button per section.
- **Secondary:** Paper fill, Ink outline and label.
- **States:** default; hover (primary fill deepens to `--coral-deep`, secondary to `--paper-deep`, label underlined);
  pressed (the hover fill, no underline, a 2px Ink ring inside the edge); focus (a 2px Ink ring 2px outside the
  button); disabled (50% opacity, no hover).
- **Shape:** fully round (`--radius-round`). Label in sentence case. The label stays inside the button at every width;
  buttons wrap onto a new line rather than leave their row.

## Card
- **For:** grouping one task's content. Square corners (radius 0), Paper fill, Ink outline, `--space-24` padding.

## Text
- **Heading:** `--text-heading`, Ink, sentence case.
- **Body:** `--text-body`, Ink.
- **Caption:** `--text-caption`, `--ink-muted`. Captions and helper text only, never body copy.

## Logo
- `logo.png`, always at its own shape: 4 wide to 1 high. Artwork keeps its own colours.
