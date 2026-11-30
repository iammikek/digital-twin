<!-- Source: PHP Documentation, php/doc-en, reference/pcre/book.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

This extension integrates regular expression pattern matching support into PHP. It is based on the free and open-source [PCRE2 library](https://pcre2project.github.io/pcre2/). This library implements regular expression pattern matching using syntax and semantics compatible with Perl, with a few [documented differences](https://pcre2project.github.io/pcre2/doc/pcre2compat/). See [Pattern Syntax](#reference.pcre.pattern.syntax) and [Pattern Modifiers](#reference.pcre.pattern.modifiers) for a detailed explanation.

To improve performance, the extension caches compiled regular expressions. Each thread has its own dedicated cache, capable of holding up to 4096 expressions.

> [!NOTE]
> When the cache is full, a batch of the oldest entries that are not currently in use is discarded to make room for new ones. The cache size is not configurable.

> [!WARNING]
> PCRE2 imposes [size and other limits](https://pcre2project.github.io/pcre2/doc/pcre2limits/) that may be relevant in some cases.
