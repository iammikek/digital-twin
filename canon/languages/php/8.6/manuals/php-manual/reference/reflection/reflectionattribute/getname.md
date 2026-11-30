<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionattribute/getname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionAttribute::getName

Gets the name of the attribute

# Description

    string ReflectionAttribute::getName()

Gets the name of the attribute.

The name is resolved when the attribute is declared, using the imports and namespace in effect at that point. The returned name is the fully qualified class name of the attribute, without a leading backslash. The attribute class does not need to exist for the name to be returned.

# Parameters

# Return Values

The name of the attribute.
