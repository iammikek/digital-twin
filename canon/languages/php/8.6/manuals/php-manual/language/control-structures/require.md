<!-- Source: PHP Documentation, php/doc-en, language/control-structures/require.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# require

`require` is identical to `include` except upon failure it will also produce an `Error` exception (`E_COMPILE_ERROR` level error prior to PHP 8.0.0) whereas `include` will only produce a warning (`E_WARNING` level error).

See the `include` documentation for how this works.
