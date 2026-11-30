<!-- Source: PHP Documentation, php/doc-en, reference/mailparse/book.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

Mailparse is an extension for parsing and working with email messages. It can deal with [RFC 822](https://datatracker.ietf.org/doc/html/rfc822) and [RFC 2045](https://datatracker.ietf.org/doc/html/rfc2045) (`MIME`) compliant messages.

Mailparse is stream based, which means that it does not keep in-memory copies of the files it processes - so it is very resource efficient when dealing with large messages.

> [!NOTE]
> Mailparse requires the [mbstring](#book.mbstring) extension, and mbstring must be loaded before mailparse.
