# Gold Chevrons for Gmail

Extension that restores gold importance chevrons in Gmail
CSS only, no JavaScript, no data collected

## Install

<!-- TODO: Firefox store URL -->

## How it works

One stylesheet on `mail.google.com`
- List view: swaps the chevron image for a gold one
- Message view: recolors the inline SVG to `#fbbc04`

Selectors avoid class names and translated labels
Gmail's markup is not a public API, so a redesign may break it

## L&F notes

24px icon variant is currently used on Gmail, but 20px more closely resemble look and feel,
that this extension tries to replicate


## Build

<!-- TODO -->

## Credits

- Inspired by [antoniocosentino/goldmarkers](https://github.com/antoniocosentino/goldmarkers)
- Icon: `label_important` from [Material Symbols](https://github.com/google/material-design-icons) by Google, Apache 2.0, recolored, see `NOTICE`

## License

Code: MIT, see `LICENSE`
Icon: Apache 2.0, see `NOTICE`

Gmail and Google are trademarks of Google LLC
Not affiliated with or endorsed by Google
