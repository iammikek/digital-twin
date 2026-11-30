<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionattribute/newinstance.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionAttribute::newInstance

Instantiates the attribute class represented by this ReflectionAttribute class and arguments

# Description

    object ReflectionAttribute::newInstance()

Instantiates the attribute class represented by this ReflectionAttribute class and arguments.

# Parameters

# Return Values

New instance of the attribute.

# Errors/Exceptions

Throws an Error if the attribute class cannot be loaded, or if the class is not declared with `#[Attribute]`.

Throws an Error if the attribute is applied to a target it cannot be used on, or if it is applied more than once and is not declared with `Attribute::IS_REPEATABLE`. For internal attributes, target validation happens here instead of at compile time when the declaration uses [\#\[\DelayedTargetValidation\]](#class.delayedtargetvalidation).

Errors and exceptions thrown by the attribute constructor are propagated.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | Now throws an Error for an internal attribute applied to an invalid target when the target validation was delayed with [\#\[\DelayedTargetValidation\]](#class.delayedtargetvalidation). |
