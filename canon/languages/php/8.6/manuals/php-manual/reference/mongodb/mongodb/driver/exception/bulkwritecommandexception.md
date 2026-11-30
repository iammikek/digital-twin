<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/exception/bulkwritecommandexception.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Exception thrown due to failed execution of a `MongoDB\Driver\BulkWriteCommand`. The methods of this class provide more details of the error that occurred, including the error reply and partial results from the bulk write.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\Driver\Exception\BulkWriteCommandException

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Exception\BulkWriteCommandException

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Exception\ServerException

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Exception\Exception

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Document

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

errorReply

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\BulkWriteCommandResult

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

partialResult

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

array

</div>

<div data-wrapper="1" role="class">

writeConcernErrors

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

array

</div>

<div data-wrapper="1" role="class">

writeErrors

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited properties

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Properties

<div data-wrapper="1" role="class">

`errorReply`  
Any top-level error that occurred when attempting to communicate with the server or execute the bulk write. This value may be `null` if the exception was thrown due to errors occurring on individual writes.

`partialResult`  
A `MongoDB\Driver\BulkWriteCommandResult` reporting the result of any successful operations that were performed before the error was encountered. This value may be `null` if it cannot be determined that at least one write was successfully performed (and acknowledged).

`writeConcernErrors`  
An array of any `MongoDB\Driver\WriteConcernError`s that occurred while executing the bulk write. This list may have multiple items if more than one server command was required to execute the bulk write.

`writeErrors`  
An array of any `MongoDB\Driver\WriteError`s that occurred during the execution of individual write operations. Array keys will correspond to the index of the write operation from `MongoDB\Driver\BulkWriteCommand`. This map will contain at most one entry if the bulk write was ordered.

</div>
