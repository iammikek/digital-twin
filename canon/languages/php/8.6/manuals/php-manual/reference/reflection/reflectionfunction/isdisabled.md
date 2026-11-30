<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionfunction/isdisabled.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionFunction::isDisabled

Checks if function is disabled

# Description

    bool ReflectionFunction::isDisabled()

Checks if the function is disabled, via the [disable_functions](#ini.disable-functions) directive.

# Parameters

# Return Values

`true` if it's disabled, otherwise `false`

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | This function has been deprecated, as `ReflectionFunction` can no longer be constructed for disabled functions. |

# See Also

ReflectionFunctionAbstract::isUserDefined, [disable_functions directive](#ini.disable-functions)
