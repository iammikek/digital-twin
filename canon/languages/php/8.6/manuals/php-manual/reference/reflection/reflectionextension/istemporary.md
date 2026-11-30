<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionextension/istemporary.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionExtension::isTemporary

Returns whether this extension is temporary

# Description

    bool ReflectionExtension::isTemporary()

Check whether the extension is temporary.

An extension is temporary when it is loaded with `dl`.

# Parameters

# Return Values

Returns `true` for extensions loaded by `dl`, `false` otherwise.

# See Also

ReflectionExtension::isPersistent
