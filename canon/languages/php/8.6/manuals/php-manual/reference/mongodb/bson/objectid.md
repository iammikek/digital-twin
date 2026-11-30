<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/objectid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

BSON type for an [ObjectId](https://www.mongodb.com/docs/manual/reference/bson-types/#objectid). The value consists of 12 bytes, where the first four bytes are a timestamp that reflect the ObjectId's creation. Specifically, the value consists of:

</div>

<div data-wrapper="1" role="class">

- a 4-byte value representing the seconds since the Unix epoch,

- a 5-byte random number unique to a machine and process, and

- a 3-byte counter, starting with a random value.

</div>

<div data-wrapper="1" role="class">

In MongoDB, each document stored in a collection requires a unique `_id` field that acts as a primary key. If an inserted document omits the `_id` field, the extension automatically generates an ObjectId for the `_id` field.

</div>

<div data-wrapper="1" role="class">

Using ObjectIds for the `_id` field provides the following additional benefits:

</div>

<div data-wrapper="1" role="class">

- The creation time of the ObjectId may be accessed using the MongoDB\BSON\ObjectId::getTimestamp method.

- Sorting on an `_id` field that stores ObjectId values is roughly equivalent to sorting by creation time.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\BSON\ObjectId

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\ObjectId

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\ObjectIdInterface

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

Methods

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
<td>PECL mongodb 1.12.0</td>
<td>Implements Stringable for PHP 8.0+.</td>
</tr>
<tr>
<td>PECL mongodb 1.3.0</td>
<td><p>Renamed from <code>MongoDB\BSON\ObjectID</code> to <code>MongoDB\BSON\ObjectId</code>.</p>
<p>Implements MongoDB\BSON\ObjectIdInterface.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.2.0</td>
<td>Implements Serializable and JsonSerializable.</td>
</tr>
</tbody>
</table>
