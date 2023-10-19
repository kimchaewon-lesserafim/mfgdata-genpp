import os

import sphinx_rtd_theme

# Configuration file for the Sphinx documentation builder.
#
# This file only contains a selection of the most common options. For a full
# list see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Path setup --------------------------------------------------------------

# If extensions (or modules to document with autodoc) are in another directory,
# add these directories to sys.path here. If the directory is relative to the
# documentation root, use os.path.abspath to make it absolute, like shown here.
#
# import os
# import sys
# sys.path.insert(0, os.path.abspath('.'))

# -- Project information -----------------------------------------------------

project = 'Permanent parameters generator'
copyright = '2020, SoftAtHome'
author = 'Alexandre Besnard'

# -- General configuration ---------------------------------------------------

# Add any Sphinx extension module names here, as strings. They can be
# extensions coming with Sphinx (named 'sphinx.ext.*') or your custom
# ones.
extensions = [
]

# List of patterns, relative to source directory, that match files and
# directories to ignore when looking for source files.
# This pattern also affects html_static_path and html_extra_path.
exclude_patterns = []

# -- Options for HTML output -------------------------------------------------

# The theme to use for HTML and HTML Help pages.  See the documentation for
# a list of builtin themes.
#
html_theme = 'sphinx_rtd_theme'

master_doc = 'index'

# Shorten the long lines in dts file. Getting a better rendering with the readthedocs.
for example in [filename for filename in os.listdir('examples') if filename != '.gitignore']:
    for filename in os.listdir('examples/' + example):
        if '.dts' in filename and 'shortened' not in filename:
            with open('examples/' + example + '/' + filename, 'r') as file:
                contents = file.readlines()
            for index, line in enumerate(contents):
                if len(line) > 110:
                    contents[index] = line[:98] + '... (cut out) ...' + line[-14:]
            with open('examples/' + example + '/' + filename[:-4] + '_shortened.dts', 'w') as file:
                file.write(''.join(contents))

