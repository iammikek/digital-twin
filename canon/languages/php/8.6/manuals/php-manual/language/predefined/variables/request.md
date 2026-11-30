<!-- Source: PHP Documentation, php/doc-en, language/predefined/variables/request.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

<div data-wrapper="1" role="variable">

\$\_REQUEST

</div>

<div data-wrapper="1" role="variable">

HTTP Request variables

</div>

# Description

<div data-wrapper="1" role="variable">

An associative `array` that by default contains the contents of `$_GET`, `$_POST` `$_COOKIE`.

</div>

# Notes

> [!NOTE]
> When running on the [command line ](#features.commandline), this will *not* include the [argv](#reserved.variables.argv) and [argc](#reserved.variables.argc) entries; these are present in the `$_SERVER` `array`.

> [!NOTE]
> The variables in `$_REQUEST` are provided to the script via the GET, POST, and COOKIE input mechanisms and therefore could be modified by the remote user and cannot be trusted. The presence and order of variables listed in this array is defined according to the PHP [request_order](#ini.request-order), and [variables_order](#ini.variables-order) configuration directives.

# See Also

<div data-wrapper="1" role="variable">

Handling external variables

</div>

<div data-wrapper="1" role="variable">

The filter extension

</div>
