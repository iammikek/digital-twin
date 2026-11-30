<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/binary.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

BSON type for binary data (i.e. array of bytes). Binary values also have a subtype, which is used to indicate what kind of data is in the byte array. Subtypes from zero to 127 are predefined or reserved. Subtypes from 128-255 are user-defined.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\BSON\Binary

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Binary

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\BinaryInterface

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Type

</div>

<div data-wrapper="1" role="class">

JsonSerializable

</div>

<div data-wrapper="1" role="class">

Stringable

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Binary::TYPE_GENERIC

</div>

<div data-wrapper="1" role="class">

0

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Binary::TYPE_FUNCTION

</div>

<div data-wrapper="1" role="class">

1

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Binary::TYPE_OLD_BINARY

</div>

<div data-wrapper="1" role="class">

2

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Binary::TYPE_OLD_UUID

</div>

<div data-wrapper="1" role="class">

3

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Binary::TYPE_UUID

</div>

<div data-wrapper="1" role="class">

4

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Binary::TYPE_MD5

</div>

<div data-wrapper="1" role="class">

5

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Binary::TYPE_ENCRYPTED

</div>

<div data-wrapper="1" role="class">

6

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Binary::TYPE_COLUMN

</div>

<div data-wrapper="1" role="class">

7

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Binary::TYPE_SENSITIVE

</div>

<div data-wrapper="1" role="class">

8

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Binary::TYPE_VECTOR

</div>

<div data-wrapper="1" role="class">

9

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Binary::TYPE_USER_DEFINED

</div>

<div data-wrapper="1" role="class">

128

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`MongoDB\BSON\Binary::TYPE_GENERIC`  
Generic binary data.

`MongoDB\BSON\Binary::TYPE_FUNCTION`  
Function.

`MongoDB\BSON\Binary::TYPE_OLD_BINARY`  
Generic binary data (deprecated in favor of `MongoDB\BSON\Binary::TYPE_GENERIC`).

`MongoDB\BSON\Binary::TYPE_OLD_UUID`  
Universally unique identifier (deprecated in favor of `MongoDB\BSON\Binary::TYPE_UUID`). When using this type, the Binary's data should be 16 bytes in length.

Historically, other drivers encoded values with this type based on their language conventions (e.g. varying endianness), which makes it non-portable. The PHP extension applies no special handling for encoding or decoding data with this type.

`MongoDB\BSON\Binary::TYPE_UUID`  
Universally unique identifier. When using this type, the Binary's data should be 16 bytes in length and encoded according to [RFC 4122](https://datatracker.ietf.org/doc/html/rfc4122).

`MongoDB\BSON\Binary::TYPE_MD5`  
MD5 hash. When using this type, the Binary's data should be 16 bytes in length.

`MongoDB\BSON\Binary::TYPE_ENCRYPTED`  
Encrypted value. This subtype is used for client-side encryption.

`MongoDB\BSON\Binary::TYPE_COLUMN`  
Column data. This subtype is used for time-series collections.

`MongoDB\BSON\Binary::TYPE_SENSITIVE`  
Sensitive data. This subtype is used for sensitive data that should be excluded from server-side logging when possible.

`MongoDB\BSON\Binary::TYPE_VECTOR`  
Vector data. This subtype is used to efficiently store vector data for use with MongoDB's vector search.

`MongoDB\BSON\Binary::TYPE_USER_DEFINED`  
User-defined type. While types between 0 and 127 are predefined or reserved, types between 128 and 255 are user-defined and may be used for anything.

</div>

# Changelog

<table role="class">
<thead>
<tr>
<th>Version</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>PECL mongodb 2.2.0</td>
<td>Added <code>MongoDB\BSON\Binary::TYPE_VECTOR</code>, as well as the MongoDB\BSON\Binary::fromVector, MongoDB\BSON\Binary::getVectorType, and MongoDB\BSON\Binary::toArray functions.</td>
</tr>
<tr>
<td>PECL mongodb 1.17.0</td>
<td>Added <code>MongoDB\BSON\Binary::TYPE_SENSITIVE</code>.</td>
</tr>
<tr>
<td>PECL mongodb 1.12.0</td>
<td><p>Implements Stringable for PHP 8.0+.</p>
<p>Added <code>MongoDB\BSON\Binary::TYPE_COLUMN</code>.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.7.0</td>
<td>Added <code>MongoDB\BSON\Binary::TYPE_ENCRYPTED</code>.</td>
</tr>
<tr>
<td>PECL mongodb 1.3.0</td>
<td>Implements MongoDB\BSON\BinaryInterface.</td>
</tr>
<tr>
<td>PECL mongodb 1.2.0</td>
<td>Implements Serializable and JsonSerializable.</td>
</tr>
</tbody>
</table>
