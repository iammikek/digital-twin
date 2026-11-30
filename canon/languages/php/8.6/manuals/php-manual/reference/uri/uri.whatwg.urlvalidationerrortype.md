<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri.whatwg.urlvalidationerrortype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="enum">

The possible validation errors defined in the [WHATWG URL Standard](https://url.spec.whatwg.org/).

</div>

# Enum synopsis

<div data-wrapper="1" role="enum">

Uri\WhatWg

</div>

<div data-wrapper="1" role="enum">

UrlValidationErrorType

</div>

<div data-wrapper="1" role="enum">

DomainToAscii

</div>

<div data-wrapper="1" role="enum">

Error during the process of converting the domain name to an ASCII string.

</div>

<div data-wrapper="1" role="enum">

DomainToUnicode

</div>

<div data-wrapper="1" role="enum">

Error during the process of converting the domain name to a Unicode string.

</div>

<div data-wrapper="1" role="enum">

DomainInvalidCodePoint

</div>

<div data-wrapper="1" role="enum">

The input's host contains a forbidden domain code point.

</div>

<div data-wrapper="1" role="enum">

HostInvalidCodePoint

</div>

<div data-wrapper="1" role="enum">

An opaque host (in a URL that is not special) contains a forbidden host code point.

</div>

<div data-wrapper="1" role="enum">

Ipv4EmptyPart

</div>

<div data-wrapper="1" role="enum">

An IPv4 address ends with a

</div>

<div data-wrapper="1" role="enum">

U+002E

</div>

<div data-wrapper="1" role="enum">

(

</div>

<div data-wrapper="1" role="enum">

.

</div>

<div data-wrapper="1" role="enum">

).

</div>

<div data-wrapper="1" role="enum">

Ipv4TooManyParts

</div>

<div data-wrapper="1" role="enum">

An IPv4 address does not consist of exactly 4 parts.

</div>

<div data-wrapper="1" role="enum">

Ipv4NonNumericPart

</div>

<div data-wrapper="1" role="enum">

An IPv4 address part is not numeric.

</div>

<div data-wrapper="1" role="enum">

Ipv4NonDecimalPart

</div>

<div data-wrapper="1" role="enum">

The IPv4 address contains numbers expressed using hexadecimal or octal digits.

</div>

<div data-wrapper="1" role="enum">

Ipv4OutOfRangePart

</div>

<div data-wrapper="1" role="enum">

An IPv4 address part exceeds

</div>

<div data-wrapper="1" role="enum">

255

</div>

<div data-wrapper="1" role="enum">

.

</div>

<div data-wrapper="1" role="enum">

Ipv6Unclosed

</div>

<div data-wrapper="1" role="enum">

An IPv6 address is missing the closing

</div>

<div data-wrapper="1" role="enum">

U+005D

</div>

<div data-wrapper="1" role="enum">

(

</div>

<div data-wrapper="1" role="enum">

\]

</div>

<div data-wrapper="1" role="enum">

).

</div>

<div data-wrapper="1" role="enum">

Ipv6InvalidCompression

</div>

<div data-wrapper="1" role="enum">

An IPv6 address begins with improper compression.

</div>

<div data-wrapper="1" role="enum">

Ipv6TooManyPieces

</div>

<div data-wrapper="1" role="enum">

An IPv6 address contains more than 8 pieces.

</div>

<div data-wrapper="1" role="enum">

Ipv6MultipleCompression

</div>

<div data-wrapper="1" role="enum">

An IPv6 address is compressed in more than one spot.

</div>

<div data-wrapper="1" role="enum">

Ipv6InvalidCodePoint

</div>

<div data-wrapper="1" role="enum">

An IPv6 address contains a code point that is neither an ASCII hex digit nor a

</div>

<div data-wrapper="1" role="enum">

U+003A

</div>

<div data-wrapper="1" role="enum">

(

</div>

<div data-wrapper="1" role="enum">

:

</div>

<div data-wrapper="1" role="enum">

). Or it unexpectedly ends.

</div>

<div data-wrapper="1" role="enum">

Ipv6TooFewPieces

</div>

<div data-wrapper="1" role="enum">

An uncompressed IPv6 address contains fewer than 8 pieces.

</div>

<div data-wrapper="1" role="enum">

Ipv4InIpv6TooManyPieces

</div>

<div data-wrapper="1" role="enum">

An IPv6 address with IPv4 address syntax: the IPv6 address has more than 6 pieces.

</div>

<div data-wrapper="1" role="enum">

Ipv4InIpv6InvalidCodePoint

</div>

<div data-wrapper="1" role="enum">

An IPv6 address with IPv4 address syntax: an IPv4 part is empty, contains a non-ASCII digit or a leading zero, or there are too many IPv4 parts.

</div>

<div data-wrapper="1" role="enum">

Ipv4InIpv6OutOfRangePart

</div>

<div data-wrapper="1" role="enum">

An IPv6 address with IPv4 address syntax: an IPv4 part exceeds

</div>

<div data-wrapper="1" role="enum">

255

</div>

<div data-wrapper="1" role="enum">

.

</div>

<div data-wrapper="1" role="enum">

Ipv4InIpv6TooFewParts

</div>

<div data-wrapper="1" role="enum">

An IPv6 address with IPv4 address syntax: an IPv4 address contains too few parts.

</div>

<div data-wrapper="1" role="enum">

InvalidUrlUnit

</div>

<div data-wrapper="1" role="enum">

A code point is found that is not a URL unit.

</div>

<div data-wrapper="1" role="enum">

SpecialSchemeMissingFollowingSolidus

</div>

<div data-wrapper="1" role="enum">

The input’s scheme is not followed by

</div>

<div data-wrapper="1" role="enum">

//

</div>

<div data-wrapper="1" role="enum">

.

</div>

<div data-wrapper="1" role="enum">

MissingSchemeNonRelativeUrl

</div>

<div data-wrapper="1" role="enum">

The input is missing a scheme, because it does not begin with an ASCII alpha, and either no base URL was provided or the base URL cannot be used as a base URL because it has an opaque path.

</div>

<div data-wrapper="1" role="enum">

InvalidReverseSoldius

</div>

<div data-wrapper="1" role="enum">

The URL has a special scheme and it uses

</div>

<div data-wrapper="1" role="enum">

U+005C

</div>

<div data-wrapper="1" role="enum">

(

</div>

<div data-wrapper="1" role="enum">

\\

</div>

<div data-wrapper="1" role="enum">

) instead of

</div>

<div data-wrapper="1" role="enum">

U+002F

</div>

<div data-wrapper="1" role="enum">

(

</div>

<div data-wrapper="1" role="enum">

/

</div>

<div data-wrapper="1" role="enum">

).

</div>

<div data-wrapper="1" role="enum">

InvalidCredentials

</div>

<div data-wrapper="1" role="enum">

The input includes credentials.

</div>

<div data-wrapper="1" role="enum">

HostMissing

</div>

<div data-wrapper="1" role="enum">

The input has a special scheme, but does not contain a host.

</div>

<div data-wrapper="1" role="enum">

PortOutOfRange

</div>

<div data-wrapper="1" role="enum">

The input’s port is too big.

</div>

<div data-wrapper="1" role="enum">

PortInvalid

</div>

<div data-wrapper="1" role="enum">

The input’s port is invalid.

</div>

<div data-wrapper="1" role="enum">

FileInvalidWindowsDriveLetter

</div>

<div data-wrapper="1" role="enum">

The input is a relative-URL string that starts with a Windows drive letter and the base URL's scheme is

</div>

<div data-wrapper="1" role="enum">

file

</div>

<div data-wrapper="1" role="enum">

.

</div>

<div data-wrapper="1" role="enum">

FileInvalidWindowsDriveLetterHost

</div>

<div data-wrapper="1" role="enum">

A

</div>

<div data-wrapper="1" role="enum">

file:

</div>

<div data-wrapper="1" role="enum">

URL's host is a Windows drive letter.

</div>
