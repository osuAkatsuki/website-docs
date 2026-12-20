# website-docs

The documents that players see at https://akatsuki.gg/doc, in all languages of the website. The English ones in `en/` are the originals, and the other folders have their translations.

## Changing a document

1. Change the document in `en/`, or add a new one there. The file's name becomes its address.
2. Run this. It has Claude translate the documents that are new, or whose English version has changed, and needs [Claude Code](https://claude.com/claude-code), logged in:

   ```bash
   python3 translate.py
   ```

3. Commit the English version and the translations together.

If a translation belongs to an older version of the English document, the website shows a notice about it. `python3 translate.py --check` lists those, and runs on every pull request.

## Correcting a translation

Change it in its language's folder. Corrections stay when the English version changes, because Claude gets the old translation to work from. Leave `reference_version` as it is: it says which version of the English document the translation belongs to.

## Adding a language

Create a folder with the code that the website uses for it, such as `cs`, and run the script.

The website gets the documents when it is built, so changes show up with its next deploy.
