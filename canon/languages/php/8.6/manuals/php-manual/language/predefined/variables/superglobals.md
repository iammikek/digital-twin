<!-- Source: PHP Documentation, php/doc-en, language/predefined/variables/superglobals.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

<div data-wrapper="1" role="variable">

Superglobals

</div>

<div data-wrapper="1" role="variable">

Built-in variables that are always available in all scopes

</div>

# Description

<div data-wrapper="1" role="variable">

Several predefined variables in PHP are "superglobals", which means they are available in all scopes throughout a script. There is no need to do `global $variable;` to access them within functions or methods.

</div>

<div data-wrapper="1" role="variable">

These superglobal variables are: `$GLOBALS`, `$_SERVER`, `$_GET`, `$_POST`, `$_FILES`, `$_COOKIE`, `$_SESSION`, `$_REQUEST`, `$_ENV`

</div>

# Notes

> [!NOTE]
> By default, all of the superglobals are available but there are directives that affect this availability. For further information, refer to the documentation for [variables_order](#ini.variables-order).

> [!NOTE]
> Superglobals cannot be used as [variable variables](#language.variables.variable) inside functions or class methods.

# See Also

<div data-wrapper="1" role="variable">

[variable scope](#language.variables.scope), The [variables_order](#ini.variables-order) directive, [The filter extension](#book.filter)

</div>
