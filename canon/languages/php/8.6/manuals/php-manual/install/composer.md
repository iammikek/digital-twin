<!-- Source: PHP Documentation, php/doc-en, install/composer.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installation of Composer and third-party packages

## Introduction to Composer

[Composer](https://getcomposer.org/) is a dependency manager for PHP that makes it possible to define third-party code packages used by a project that can then be easily installed and updated. It leverages the built-in [class autoloading features](#language.oop5.autoload) of PHP, repositories of PHP packages such as [Packagist](https://packagist.org), and common project layout and coding conventions.

For example, if a PHP application or website needs to work with UUID values, [Ben Ramsey's `ramsey/uuid` package](https://packagist.org/packages/ramsey/uuid) that implements the widely known and used types of UUIDs that are defined by [RFC 4122](https://datatracker.ietf.org/doc/html/rfc4122) could be used.

Briefly, this is done by creating a `composer.json` in the project, using Composer to install the latest version of the package, and including Composer's autoload script to make it available to the code. The [Composer "Basic Usage" documentation](https://getcomposer.org/doc/01-basic-usage.md) goes into this in more depth.

<div class="example">

<div class="title">

`composer.json` that requires a single package

</div>

```
{
    "require": {
        "ramsey/uuid": "^4.7"
    }
}

   
```

</div>
