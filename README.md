# xeeonos.github.io
The official website of XeeonOS: https://xeeonos.github.io

The pages are static and generated: do not edit the HTML in `en/`, `it/`, `de/`, `fr/`, `es/`, `pt-br/` or the root
`index.html` by hand.

- `src/gen.py`: the page templates. `src/<language>.py`: the texts, one file per language.
- `style.css`, `site.js`, `img/`, `video/`, `fonts/`: used as they are.
- `src/record/`: how the screenshots and videos of the desktop were made.

After a change, rebuild and commit the result (Python 3, nothing to install):

```
python3 src/gen.py
```

To look at it locally: `python3 -m http.server` and open http://localhost:8000.
GitHub Pages publishes `main` as soon as something is merged.
Inter and JetBrains Mono are served from `fonts/` under the SIL Open Font License.
