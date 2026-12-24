# The Family Press

A newspaper for a family that runs its kitchen like a restaurant and its backyard like a town. The Bennett Bulletin is a fictional demonstration. No account or service is needed to read the finished files.

## Make your own family newspaper

Start with [the printable example](demo/Bennett-Bulletin.pdf). Pick a lead story together, put the week?s plans on page two, and let each child contribute a question or drawing. You can do this on paper without installing anything.

Anyone is welcome to use and adapt the publishing engine and templates for their own family newspaper. The bundled fonts retain their own licenses.

For a digital edition, choose **Code ? Download ZIP** and extract it into a private local folder. Run the sample below first. Edit issue.json for the headlines, dates, reading order and puzzle, then bulletin.py for the remaining Bennett stories and captions. Replace the example art in assets. For an outside letter, edit sister.json and the family-specific headings and sign-off in sister.py. Review the rendered files before sharing.

This repository is public. Keep real names, schedules, photos and generated family editions out of public forks, commits and issues.

## Try a meeting

1. Open [the one-page agenda](demo/Agenda.pdf) beside [the council proof](demo/Council-Proof.pdf). Ask whether to set aside the sunny fence for wildlife and whether to serve pancakes on Friday.
2. See how both decisions change [the Sunday paper](demo/Bennett-Bulletin.pdf). Print US Letter, portrait, double-sided, long-edge flip, actual size. Print [the refrigerator copy](demo/Refrigerator.pdf) separately. The three symbols identify first readers.
3. Save [the phone edition](demo/Bennett-Bulletin.html) and open it locally in a browser. The links at the top jump to each desk. GitHub may show source until you download it.
4. For a different audience, try [a Christmas insert](sister-cities/Christmas.pdf) or [the web letter](sister-cities/Christmas.html). This is an occasional, independently written dispatch.

## Rebuild the fictional example

Use Python 3.11+ and current Google Chrome. From this directory run:

    python -m pip install -r requirements.txt
    python -m unittest
    python build.py
    python build.py --sister-cities

With no local Chrome, install Playwright Chromium using `python -m playwright install chromium` and add `--channel chromium` to the builds. Use normal Python with assertions enabled. The renderer goes offline after launch. Each command writes its own directory and ZIP. Only files rendered during that invocation enter its archive. A failed build leaves prior artifacts in place. Check success before sharing.

The default command produces Family-Press.zip. Only the fictional demo is suitable for general distribution. Sister-Cities.zip contains the Christmas PDF, HTML and font licenses. The second command reads sister.json independently. It permits only an explicitly approved outside audience and exact fields, and escapes letter text. Approval is an editorial flag in this example. It cannot detect personal details in prose or enforce who edited it. Review the final rendered copy after every edit. Never put real household material in this repository.

## Source map

- issue.json supplies edition metadata, dated rows, anchor, rotation order, reports and puzzle. bulletin.py contains issue-specific copy, proof changes and composition. When changing dates, update the dated stories and forecasts and check the reader order.
- layouts.py and press.css supply common typography, folios and components. build.py renders, checks print geometry, phone widths and page count, and packages each output. sister.py owns the narrow external template.
- assets includes original AI-generated artwork and the OFL font files and licenses for [Brawler](https://github.com/google/fonts/tree/main/ofl/brawler) and [UnifrakturMaguntia](https://github.com/google/fonts/tree/main/ofl/unifrakturmaguntia).
- [Product specification](SPEC.md) · [Editorial guide](EDITORIAL.md) · [Visual guide](VISUAL.md)

This is a reference issue, with scripted editorial decisions. There is no live household data, identity service, meeting importer, scheduler, hosting or distribution. A new issue needs editorial work and proofing.

