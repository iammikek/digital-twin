<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty/ispublic.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionProperty::isPublic

Checks if property is public

# Description

    bool ReflectionProperty::isPublic()

Checks whether the property is public.

# Parameters

# Return Values

`true` if the property is marked public, `false` otherwise.

> [!NOTE]
> Note this refers only to the main visibility, and not to a [set-visibility](#language.oop5.visibility-members-aviz), if specified.

# Notes

> [!NOTE]
> Be aware that a property being `public` does not always imply is it publicly writeable. A property could be virtual with no `set` hook, or it could be `readonly` and already have been written to, or it could have a [`set` visibility defined](#language.oop5.visibility-members-aviz) that is non-public. In all of those cases, this method will return `true` but the property will not be writeable.

# See Also

ReflectionProperty::isProtected, ReflectionProperty::isProtectedSet, ReflectionProperty::isPrivate, ReflectionProperty::isPrivateSet, ReflectionProperty::isReadOnly, ReflectionProperty::isStatic
