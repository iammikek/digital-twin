<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/session.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The `MongoDB\Driver\Session` class represents a client session and is returned by MongoDB\Driver\Manager::startSession. Commands, queries, and write operations may then be associated with the session.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\Driver\Session

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Session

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

MongoDB\Driver\Session::TRANSACTION_NONE

</div>

<div data-wrapper="1" role="class">

none

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Session::TRANSACTION_STARTING

</div>

<div data-wrapper="1" role="class">

starting

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Session::TRANSACTION_IN_PROGRESS

</div>

<div data-wrapper="1" role="class">

in_progress

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Session::TRANSACTION_COMMITTED

</div>

<div data-wrapper="1" role="class">

committed

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Session::TRANSACTION_ABORTED

</div>

<div data-wrapper="1" role="class">

aborted

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`MongoDB\Driver\Session::TRANSACTION_NONE`  
There is no transaction in progress.

`MongoDB\Driver\Session::TRANSACTION_STARTING`  
A transaction has been started, but no operation has been sent to the server.

`MongoDB\Driver\Session::TRANSACTION_IN_PROGRESS`  
A transaction is in progress.

`MongoDB\Driver\Session::TRANSACTION_COMMITTED`  
The transaction was committed.

`MongoDB\Driver\Session::TRANSACTION_ABORTED`  
The transaction was aborted.

</div>
