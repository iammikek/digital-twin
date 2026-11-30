<!-- Source: PHP Documentation, php/doc-en, language/predefined/attributes/returntypewillchange.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

As of PHP 8.1.0, a tentative phase of transitioning to return type declarations for internal class methods began.

</div>

<div data-wrapper="1" role="class">

Most non-final internal methods now require overriding methods to declare a compatible return type. Otherwise, a deprecation notice is emitted during inheritance validation warning that the signature violates covariance rules.

</div>

<div data-wrapper="1" role="class">

In a future PHP version, method signature checking will become strict, and mismatches will cause a fatal error.

</div>

<div data-wrapper="1" role="class">

In case the return type cannot be declared for an overriding method due to PHP cross-version compatibility concerns, or the overriding method declares an incompatible return type, a `#[\ReturnTypeWillChange]` attribute can be added to silence the deprecation notice.

</div>

> [!WARNING]
> When overriding methods defined in user-defined classes, return types are checked strictly. A fatal error is emitted on mismatch, even if the overriding method is marked with the attribute.
>
> The `ReturnTypeWillChange` attribute suppresses deprecation warnings *only* during the tentative return type phase. After strict type checking is enforced, the attribute will stop working and a mismatch in the overriding method signature of an internal class will cause a fatal error.

# Class synopsis

<div role="class" data-wrapper="1" role="attribute">

\#\[\Attribute(\Attribute::TARGET_METHOD)\]

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

ReturnTypeWillChange

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# See Also

<div data-wrapper="1" role="class">

[Attributes overview](#language.attributes)

</div>
