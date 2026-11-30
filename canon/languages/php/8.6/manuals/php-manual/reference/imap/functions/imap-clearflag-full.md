<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-clearflag-full.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_clearflag_full

Clears flags on messages

# Description

    true imap_clearflag_full(IMAP\Connection $imap, string $sequence, string $flag, [int $options = 0])

This function causes a store to delete the specified `flag` to the flags set for the messages in the specified `sequence`.

# Parameters

`sequence`  
A sequence of message numbers. You can enumerate desired messages with the `X,Y` syntax, or retrieve all messages within an interval with the `X:Y` syntax

`flag`  
The flags which you can unset are "\\Seen", "\\Answered", "\\Flagged", "\\Deleted", and "\\Draft" (as defined by [RFC2060](https://datatracker.ietf.org/doc/html/rfc2060))

`options`  
`options` are a bit mask and may contain the single option:

- `ST_UID` - The sequence argument contains UIDs instead of sequence numbers

# Return Values

# Errors/Exceptions

Throws a `ValueError` if `options` is invalid.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | A `ValueError` is now thrown on invalid `options` parameter values. Previously, a warning was emitted and the function returned `false`. |

# See Also

`imap_setflag_full`
