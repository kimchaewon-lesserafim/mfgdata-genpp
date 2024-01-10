# Permanent parameters generator

[Read the online docs](http://sah1lpt436dev.softathome.com:9090/doc/genpp/latest)

**PLEASE CONFORM TO COMMIT MESSAGE TEMPLATE FOR DOC GENERATION**

Commit message template:
```
[change type]: commit title (keep it and clearly describing what's inside the change)

Commit description, put in whatever you wish.
```
`change type` should be one of:
- new: commit introduces a new feature
- chg: commit is a change of feature, or a feature new small subset
- fix: bugfixing

If your commit should not appear in changelog (version bump for instance),
only put `!minor` in the commit title.

## Documentation

The genPP tool has some documentation that needs to be generated. this can be done with the following commands.

### Create html docs
```
docker run -it --rm -v ./:/genpp python:3 /bin/bash
pip install sphinx sphinx_rtd_theme
cd genpp/doc
sphinx-build source build
```

### Create pdf
```
docker run -it --rm -v ./:/genpp python:3 /bin/bash
pip install sphinx sphinx_rtd_theme
apt update && apt install -y texlive-latex-recommended texlive-fonts-recommended tex-gyre texlive-latex-extra latexmk
cd genpp/doc
sphinx-build -b latex source build
cd build
make
```