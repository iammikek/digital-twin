<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/writeconcern/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\WriteConcern::\_\_construct

Create a new WriteConcern

# Description

    MongoDB\Driver\WriteConcern::__construct(string $w, [int $wtimeout = null], [bool $journal = null])

Constructs a new `MongoDB\Driver\WriteConcern`, which is an immutable value object.

# Parameters

`w`  
<table>
<caption>Write concern</caption>
<thead>
<tr>
<th>Value</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>1</td>
<td>Requests acknowledgement that the write operation has propagated to the standalone <code>mongod</code> or the primary in a replica set. This is the default write concern for MongoDB.</td>
</tr>
<tr>
<td>0</td>
<td>Requests no acknowledgment of the write operation. However, this may return information about socket exceptions and networking errors to the application.</td>
</tr>
<tr>
<td>&lt;integer greater than 1&gt;</td>
<td>Numbers greater than 1 are valid only for replica sets to request acknowledgement from specified number of members, including the primary.</td>
</tr>
<tr>
<td><code>MongoDB\Driver\WriteConcern::MAJORITY</code></td>
<td><p>Requests acknowledgment that write operations have propagated to the majority of voting nodes, including the primary, and have been written to the on-disk journal for these nodes.</p>
<p>Prior to MongoDB 3.0, this refers to the majority of replica set members (not just voting nodes).</p></td>
</tr>
<tr>
<td>string</td>
<td>A string value is interpereted as a tag set. Requests acknowledgement that the write operations have propagated to a replica set member with the specified tag.</td>
</tr>
</tbody>
</table>

`wtimeout`  
How long to wait (in milliseconds) for secondaries before failing.

`wtimeout` causes write operations to return with an error (`WriteConcernError`) after the specified limit, even if the required write concern will eventually succeed. When these write operations return, MongoDB does not undo successful data modifications performed before the write concern exceeded the `wtimeout` time limit.

If specified, `wtimeout` must be a signed 64-bit integer greater than or equal to zero.

| Value                      | Description                              |
|----------------------------|------------------------------------------|
| 0                          | Block indefinitely. This is the default. |
| \<integer greater than 0\> | Milliseconds to wait until returning.    |

Write concern timeout

`journal`  
Wait until mongod has applied the write to the journal.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\InvalidArgumentException

if

w

is invalid or

wtimeout

is either negative or greater than the bounds of a signed 32-bit integer.

# Changelog

| Version            | Description                                         |
|--------------------|-----------------------------------------------------|
| PECL mongodb 1.7.0 | The `wTimeout` parameter now accepts 64-bit values. |

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\WriteConcern::__construct` example

</div>

```
<?php

/* Request write acknowledgement from the majority of the replica set nodes */
$wc = new MongoDB\Driver\WriteConcern(MongoDB\Driver\WriteConcern::MAJORITY, 500);

/* Request write acknowledgement from a node configured with the "MultipleDC" tag */
$wc = new MongoDB\Driver\WriteConcern("MultipleDC", 500);

?>

   
```

</div>

# See Also

Write Concern reference
