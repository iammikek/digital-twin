<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/clientencryption.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The `MongoDB\Driver\ClientEncryption` class handles creation of data keys for client-side encryption, as well as manually encrypting and decrypting values.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\Driver\ClientEncryption

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\ClientEncryption

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\ClientEncryption::AEAD_AES_256_CBC_HMAC_SHA_512_DETERMINISTIC

</div>

<div data-wrapper="1" role="class">

AEAD_AES_256_CBC_HMAC_SHA_512-Deterministic

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\ClientEncryption::AEAD_AES_256_CBC_HMAC_SHA_512_RANDOM

</div>

<div data-wrapper="1" role="class">

AEAD_AES_256_CBC_HMAC_SHA_512-Random

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\ClientEncryption::ALGORITHM_INDEXED

</div>

<div data-wrapper="1" role="class">

Indexed

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\ClientEncryption::ALGORITHM_UNINDEXED

</div>

<div data-wrapper="1" role="class">

Unindexed

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\ClientEncryption::ALGORITHM_RANGE

</div>

<div data-wrapper="1" role="class">

Range

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\ClientEncryption::QUERY_TYPE_EQUALITY

</div>

<div data-wrapper="1" role="class">

equality

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\ClientEncryption::QUERY_TYPE_RANGE

</div>

<div data-wrapper="1" role="class">

range

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`MongoDB\Driver\ClientEncryption::AEAD_AES_256_CBC_HMAC_SHA_512_DETERMINISTIC`  
Specifies an algorithm for [deterministic encryption](https://www.mongodb.com/docs/manual/core/csfle/fundamentals/encryption-algorithms/#deterministic-encryption), which is suitable for querying.

`MongoDB\Driver\ClientEncryption::AEAD_AES_256_CBC_HMAC_SHA_512_RANDOM`  
Specifies an algorithm for [randomized encryption](https://www.mongodb.com/docs/manual/core/csfle/fundamentals/encryption-algorithms/#randomized-encryption)

`MongoDB\Driver\ClientEncryption::ALGORITHM_INDEXED`  
Specifies an algorithm for an indexed, encrypted payload, which can be used with queryable encryption.

To insert or query with an indexed, encrypted payload, the `MongoDB\Driver\Manager` must be configured with the `"autoEncryption"` driver option. The `"bypassQueryAnalysis"` auto encryption option may be `true`. The `"bypassAutoEncryption"` auto encryption option must be `false`.

`MongoDB\Driver\ClientEncryption::ALGORITHM_UNINDEXED`  
Specifies an algorithm for an unindexed, encrypted payload.

`MongoDB\Driver\ClientEncryption::ALGORITHM_RANGE`  
Specifies an algorithm for a range encrypted payload, which can be used with queryable encryption.

To query with a range encrypted payload, the `MongoDB\Driver\Manager` must be configured with the `"autoEncryption"` driver option. The `"bypassQueryAnalysis"` auto encryption option may be `true`. The `"bypassAutoEncryption"` auto encryption option must be `false`.

> [!NOTE]
> The extension does not yet support range queries for Decimal128 BSON field types.

`MongoDB\Driver\ClientEncryption::QUERY_TYPE_EQUALITY`  
Specifies an equality query type, which is used in conjunction with `MongoDB\Driver\ClientEncryption::ALGORITHM_INDEXED`.

`MongoDB\Driver\ClientEncryption::QUERY_TYPE_RANGE`  
Specifies a range query type, which is used in conjunction with `MongoDB\Driver\ClientEncryption::ALGORITHM_RANGE`.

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
<td>PECL mongodb 2.0.0</td>
<td><p>Removed <code>MongoDB\Driver\ClientEncryption::ALGORITHM_RANGE_PREVIEW</code> and <code>MongoDB\Driver\ClientEncryption::QUERY_TYPE_RANGE_PREVIEW</code>.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.20.0</td>
<td><p>Added <code>MongoDB\Driver\ClientEncryption::ALGORITHM_RANGE</code> and <code>MongoDB\Driver\ClientEncryption::QUERY_TYPE_RANGE</code>.</p>
<p>Deprecated <code>MongoDB\Driver\ClientEncryption::ALGORITHM_RANGE_PREVIEW</code> and <code>MongoDB\Driver\ClientEncryption::QUERY_TYPE_RANGE_PREVIEW</code>.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.16.0</td>
<td>Added <code>MongoDB\Driver\ClientEncryption::ALGORITHM_RANGE_PREVIEW</code> and <code>MongoDB\Driver\ClientEncryption::QUERY_TYPE_RANGE_PREVIEW</code>.</td>
</tr>
<tr>
<td>PECL mongodb 1.14.0</td>
<td>Added <code>MongoDB\Driver\ClientEncryption::ALGORITHM_INDEXED</code>, <code>MongoDB\Driver\ClientEncryption::ALGORITHM_UNINDEXED</code>, and <code>MongoDB\Driver\ClientEncryption::QUERY_TYPE_EQUALITY</code>.</td>
</tr>
</tbody>
</table>

# See Also

<div data-wrapper="1" role="class">

MongoDB\Driver\Manager::createClientEncryption

</div>
