<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/writeresult.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The `MongoDB\Driver\WriteResult` class encapsulates information about an executed `MongoDB\Driver\BulkWrite` and may be returned by MongoDB\Driver\Manager::executeBulkWrite.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\Driver\WriteResult

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\WriteResult

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

insertedCount

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

matchedCount

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

modifiedCount

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

deletedCount

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

upsertedCount

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Server

</div>

<div data-wrapper="1" role="class">

server

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

array

</div>

<div data-wrapper="1" role="class">

upsertedIds

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

array

</div>

<div data-wrapper="1" role="class">

writeErrors

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\WriteConcernError

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

writeConcernError

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\WriteConcern

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

writeConcern

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

array

</div>

<div data-wrapper="1" role="class">

errorReplies

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`insertedCount`  
The number of documents inserted (excluding upserts), or `null` if the write concern did not request acknowledgement.

`matchedCount`  
The number of documents matched by update and replace operations, or `null` if the write concern did not request acknowledgement.

`modifiedCount`  
The number of documents modified by update and replace operations, or `null` if the write concern did not request acknowledgement or if the server did not report this information.

`deletedCount`  
The number of documents deleted, or `null` if the write concern did not request acknowledgement.

`upsertedCount`  
The number of documents upserted, or `null` if the write concern did not request acknowledgement.

`server`  
The server that executed the bulk write.

`upsertedIds`  
An array of `_id` values for upserted documents. Array keys will correspond to the index of the write operation from `MongoDB\Driver\BulkWrite`.

`writeErrors`  
An array of `MongoDB\Driver\WriteError`s for any write errors that occurred during execution.

`writeConcernError`  
The `MongoDB\Driver\WriteConcernError` that occurred, or `null` if no write concern error occurred.

`writeConcern`  
The `MongoDB\Driver\WriteConcern` used for the bulk write, or `null` if not available.

`errorReplies`  
An array of error reply documents from the server.

</div>

# Changelog

| Version            | Description                       |
|--------------------|-----------------------------------|
| PECL mongodb 2.3.0 | Added public readonly properties. |
