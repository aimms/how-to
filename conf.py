"""Sphinx configuration of How-To.

Only what is particular to this site. Everything else (extensions, intersphinx,
linkcheck, spelling, analytics, the theme options) is shared by all aimms help sites
and lives in sphinx-aimms-theme (sphinx_aimms_theme/site.py): change it there, for
every site at once. The pipeline fails on anything else in this file.
"""
from sphinx_aimms_theme.site import site_config

globals().update(site_config(
    title='How-To',
    url='https://how-to.aimms.com/',
    home_page_title='AIMMS How-To',
    home_page_description="AIMMS How-To is a support knowledge base for everyone involved in projects that use AIMMS. You'll find help tutorials, best practices, and practical guidance for using AIMMS Optimization Tooling.",
    home_search_suggestions='WinUI to WebUI, SENSAI, WebUI, AIMMS Cloud, Licensing, Data Exchange',
    section_icons={
        'articles/363/363-getting-started-aimms': 'start',
        'licensing/index': 'key',
        'aimms-ide/index': 'ide',
        'aimms-language/index': 'code',
        'algorithmic-capabilities/index': 'bars',
        'aimms-sensai/index': 'sparkle',
        'aimms-libraries/index': 'books',
        'aimms-pro-cloud-platform/index': 'cloud',
        'integrations-data-exchange/index': 'exchange',
        'webui/index': 'webui',
        'software-evolution/index': 'history',
        'examples/index': 'box',
        'toolkit/index': 'toolbox',
        'https://documentation.aimms.com/': 'book',
        'https://elearning.aimms.com/': 'cap',
        'https://www.aimms.com/support/downloads/#aimms-dev-download': 'download',
        'https://www.aimms.com/support/downloads/#aimms-other-download': 'box',
    },
    numbered_figures=True,
    repo_url='https://github.com/aimms/how-to',
    linkcheck_ignore=[
        'https://www\\.cenapad\\.unicamp\\.br/*',
    ],
    extra_files=[
        'ContentIndex.html',
    ],
    old_folders={
        'articles/': 'Articles/',
        'examples/': 'C_Examples/',
        'toolkit/': 'C_Toolkit/',
    },
))
