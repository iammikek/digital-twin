<!-- Source: PHP Documentation, php/doc-en, reference/taint/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

Taint 3.x requires PHP 8.0 or newer. For PHP 7.x use the taint 2.1.x releases, and for PHP 5.x the taint 1.x releases.

## Resource Types

Taint defines no resource types. The taint mark itself is stored in the internal `zend_string` structure, not in a user-visible resource.
