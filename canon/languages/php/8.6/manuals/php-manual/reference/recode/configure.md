<!-- Source: PHP Documentation, php/doc-en, reference/recode/configure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installation

## PHP 7.4

7.4.0

<https://pecl.php.net/package/recode>.

## PHP \< 7.4

To be able to use the functions defined in this module you must compile your PHP interpreter using the `--with-recode[=DIR]` option.

> [!WARNING]
> Crashes and startup problems of PHP may be encountered when loading the recode as extension **after** loading any extension of [mysql](#ref.mysql) or [imap](#ref.imap). Loading the recode before those extension has proved to fix the problem. This is due a technical problem that both the c-client library used by imap and recode have their own `hash_lookup()` function and both mysql and recode have their own `hash_insert` function.
