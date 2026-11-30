<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionextension/ispersistent.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionExtension::isPersistent

Returns whether this extension is persistent

# Description

    bool ReflectionExtension::isPersistent()

Check whether the extension is persistent.

An extension is persistent when it is loaded using `php.ini`. An extension is temporary, not persistent, when it is loaded with `dl`.

# Parameters

# Return Values

Returns `true` for extensions loaded by [`extension`](#ini.extension), `false` otherwise.

# See Also

ReflectionExtension::isTemporary
