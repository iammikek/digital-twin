<!-- Source: PHP Documentation, php/doc-en, reference/recode/book.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

This module contains an interface to the GNU Recode library. The GNU Recode library converts files between various coded character sets and surface encodings. When this cannot be achieved exactly, it may get rid of the offending characters or fall back on approximations. The library recognises or produces nearly 150 different character sets and is able to convert files between almost any pair. Most [RFC 1345](https://datatracker.ietf.org/doc/html/rfc1345) character sets are supported.

> [!NOTE]
> This extension is unbundled and moved to [PECL](https://pecl.php.net/package/recode) as of PHP 7.4.0. Consider to use the [Multibyte String](#book.mbstring) or [iconv](#book.iconv) extensions instead.
