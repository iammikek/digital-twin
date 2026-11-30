<!-- Source: PHP Documentation, php/doc-en, language/types/relative-class-types.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Relative class types

These type declarations can only be used within classes.

## `self`

The value must be an [`instanceof`](#language.operators.type) the same class as the one in which the type declaration is used.

## `parent`

The value must be an [`instanceof`](#language.operators.type) a parent of the class in which the type declaration is used.

## static

`static` is a return-only type which requires that the value returned must be an [`instanceof`](#language.operators.type) the same class as the one the method is called in. Available as of PHP 8.0.0.
