<!-- Source: PHP Documentation, php/doc-en, reference/intl/intllistformatter/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlListFormatter::\_\_construct

Creates a new IntlListFormatter instance

# Description

<div data-wrapper="1" role="IntlListFormatter">

public

</div>

<div data-wrapper="1" role="IntlListFormatter">

IntlListFormatter::\_\_construct

</div>

<div data-wrapper="1" role="IntlListFormatter">

string

</div>

<div data-wrapper="1" role="IntlListFormatter">

locale

</div>

<div data-wrapper="1" role="IntlListFormatter">

int

</div>

<div data-wrapper="1" role="IntlListFormatter">

type

</div>

<div data-wrapper="1" role="IntlListFormatter">

IntlListFormatter::TYPE_AND

</div>

<div data-wrapper="1" role="IntlListFormatter">

int

</div>

<div data-wrapper="1" role="IntlListFormatter">

width

</div>

<div data-wrapper="1" role="IntlListFormatter">

IntlListFormatter::WIDTH_WIDE

</div>

Creates a new `IntlListFormatter` instance for the given locale.

# Parameters

`locale`  
The locale to use for formatting.

`type`  
The list type. One of the `IntlListFormatter::TYPE_*` constants: `IntlListFormatter::TYPE_AND`, `IntlListFormatter::TYPE_OR`, or `IntlListFormatter::TYPE_UNITS`.

`width`  
The list width. One of the `IntlListFormatter::WIDTH_*` constants: `IntlListFormatter::WIDTH_WIDE`, `IntlListFormatter::WIDTH_SHORT`, or `IntlListFormatter::WIDTH_NARROW`.

# Errors/Exceptions

Throws an IntlException if the formatter cannot be created (e.g. invalid locale or ICU version is below 67).

# Changelog

| Version | Description          |
|---------|----------------------|
| 8.5.0   | The class was added. |

# See Also

IntlListFormatter::format
