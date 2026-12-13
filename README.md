# Cybersecurity Mind Map

A study mind map of cybersecurity, in four branches:

1. Foundational principles
2. Threat landscape
3. Cyber laws in India
4. Ethics and case studies

![Cybersecurity mind map](cybersecurity-mindmap.png)

## Files

| File | What it is |
| --- | --- |
| `index.html` | Interactive website: expand branches, search, zoom, list view, light/dark. Open it in any browser. |
| `cybersecurity-mindmap.png` | Poster, dark |
| `cybersecurity-mindmap-print.png` | Poster, white background for printing |
| `cybersecurity-mindmap.svg` | Scalable version of the dark poster |
| `src/` | Content and scripts that generate the above |

## Editing

All text is in `src/content.py`. After changing it, run:

```sh
python3 src/site.py     # rebuilds index.html
python3 src/picture.py  # rebuilds the SVG (and print.svg)
```

The PNG files are exported from those SVGs with a browser and are not rebuilt by the scripts.

## Accuracy

The legal position is as understood in December 2026. This is a study aid, not legal advice: check provisions against India Code and the Gazette of India. Case details come from course notes, press reports and secondary summaries, and the Gujarat fraud crackdown case is not independently verified.
